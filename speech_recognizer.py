"""
语音识别模块
使用 speech_recognition 支持多种识别引擎
"""
import speech_recognition as sr
import threading


class SpeechRecognizer:
    """语音识别器类"""

    def __init__(self, engine='google', language='zh-CN'):
        """初始化语音识别器

        Args:
            engine: 识别引擎
                - 'google': Google Speech (在线，支持中文，准确度高)
                - 'sphinx': PocketSphinx (离线，仅英文，准确度低)
            language: 识别语言
                - 'zh-CN': 中文（普通话）
                - 'en-US': 英文
        """
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False
        self._audio = None
        self.engine = engine
        self.language = language

        # 调整识别器参数以提高准确度
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.pause_threshold = 0.8

        print(f"✓ 语音识别器初始化成功 (引擎: {engine}, 语言: {language})")

    def start_listening(self, callback=None):
        """开始录音

        Args:
            callback: 录音状态回调函数

        Returns:
            bool: 是否成功开始录音
        """
        if self.is_listening:
            return False

        def listen_thread():
            try:
                with self.microphone as source:
                    self.is_listening = True
                    if callback:
                        callback("adjusting")

                    # 调整环境噪音（首次使用时）
                    self.recognizer.adjust_for_ambient_noise(source, duration=1)

                    if callback:
                        callback("listening")

                    # 开始录音
                    self._audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=30)

                    if callback:
                        callback("stopped")

            except sr.WaitTimeoutError:
                if callback:
                    callback("timeout")
            except Exception as e:
                print(f"录音错误: {e}")
                if callback:
                    callback("error")
            finally:
                self.is_listening = False

        # 在新线程中开始录音
        thread = threading.Thread(target=listen_thread, daemon=True)
        thread.start()
        return True

    def recognize_speech(self):
        """识别录制的语音

        Returns:
            str: 识别的文本，失败返回 None
        """
        if self._audio is None:
            return None

        try:
            # 根据选择的引擎进行识别
            if self.engine == 'google':
                # 使用 Google Speech API (在线)
                text = self.recognizer.recognize_google(self._audio, language=self.language)
            elif self.engine == 'sphinx':
                # 使用 PocketSphinx (离线，仅英文)
                text = self.recognizer.recognize_sphinx(self._audio)
            else:
                print(f"未知的识别引擎: {self.engine}")
                text = None

            self._audio = None  # 清空音频数据
            return text
        except sr.UnknownValueError:
            print("无法识别语音")
            self._audio = None
            return None
        except sr.RequestError as e:
            print(f"识别引擎错误: {e}")
            if self.engine == 'google':
                print("提示: Google 引擎需要网络连接")
            self._audio = None
            return None
        except Exception as e:
            print(f"识别错误: {e}")
            self._audio = None
            return None

    def stop_listening(self):
        """停止录音"""
        self.is_listening = False

    def quick_recognize(self):
        """快速语音识别（一步完成录音和识别）

        Returns:
            str: 识别的文本，失败返回 None
        """
        try:
            with self.microphone as source:
                # 调整环境噪音
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)

                # 录音
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=30)

                # 识别
                if self.engine == 'google':
                    text = self.recognizer.recognize_google(audio, language=self.language)
                elif self.engine == 'sphinx':
                    text = self.recognizer.recognize_sphinx(audio)
                else:
                    text = None

                return text

        except sr.WaitTimeoutError:
            print("录音超时")
            return None
        except sr.UnknownValueError:
            print("无法识别语音")
            return None
        except sr.RequestError as e:
            print(f"识别引擎错误: {e}")
            if self.engine == 'google':
                print("提示: Google 引擎需要网络连接")
            return None
        except Exception as e:
            print(f"识别错误: {e}")
            return None
