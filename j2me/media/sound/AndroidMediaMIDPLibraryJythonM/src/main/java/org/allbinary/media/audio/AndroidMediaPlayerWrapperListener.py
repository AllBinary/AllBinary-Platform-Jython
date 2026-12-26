# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class AndroidMediaPlayerWrapperListener(object):
    class MediaPlayerOnBufferingUpdateListener(MediaPlayer.OnBufferingUpdateListener):
        

        @java_hints(mediaPlayer="MediaPlayer", i="int")
        def onBufferingUpdate(self, mediaPlayer, i):
            from ab.android.media.MediaPlayer import MediaPlayer
            pass
    class MediaPlayerOnPreparedListener(MediaPlayer.OnPreparedListener):
        

        @java_hints(mp="MediaPlayer")
        def onPrepared(self, mp):
            from ab.android.media.MediaPlayer import MediaPlayer
            pass
    class MediaPlayerOnErrorListener(MediaPlayer.OnErrorListener):
        

        @java_hints(mp="MediaPlayer", what="int", extra="int")
        def onError(self, mp, what, extra):
            from ab.android.media.MediaPlayer import MediaPlayer
            return False
    class MediaPlayerOnCompletionListener(MediaPlayer.OnCompletionListener):
        

        @java_hints(mp="MediaPlayer")
        def onCompletion(self, mp):
            from ab.android.media.MediaPlayer import MediaPlayer
            pass
    @java_inherited_overloads
    class AndroidMediaPlayerOnBufferingUpdateListener(MediaPlayerOnBufferingUpdateListener):
        def _java_defaults(self):
            vars(self).setdefault("ON_BUFFERING_UPDATE", None)
            vars(self).setdefault("androidMediaPlayerWrapperListener", None)

        def _init_fields(self):
            self.ON_BUFFERING_UPDATE = "onBufferingUpdate()"
            if "androidMediaPlayerWrapperListener" not in vars(self): self.androidMediaPlayerWrapperListener = None
        

        @java_hints(androidMediaPlayerWrapperListener="AndroidMediaPlayerWrapperListener")
        def __init__(self, androidMediaPlayerWrapperListener):
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnBufferingUpdateListener._java_defaults(self)
            super(AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnBufferingUpdateListener, self).__init__()
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnBufferingUpdateListener._init_fields(self)
            self.androidMediaPlayerWrapperListener = androidMediaPlayerWrapperListener
        

        @java_hints(mediaPlayer="MediaPlayer", i="int")
        def onBufferingUpdate(self, mediaPlayer, i):
            from ab.javax.microedition.media.PlayerListener import PlayerListener
            from ab.android.media.MediaPlayer import MediaPlayer
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.logic.string.StringMaker import StringMaker
            logUtil = LogUtil.getInstance()
            logUtil.putF(unicode(StringMaker().append("Update buffer: ").appendint(i).append("%")), self, self.ON_BUFFERING_UPDATE)
            self.androidMediaPlayerWrapperListener.androidMediaPlayerWrapper.update(PlayerListener.DEVICE_UNAVAILABLE)
    @java_inherited_overloads
    class AndroidMediaPlayerOnPreparedListener(MediaPlayerOnPreparedListener):
        def _java_defaults(self):
            vars(self).setdefault("ON_PREPARE", None)
            vars(self).setdefault("androidMediaPlayerWrapperListener", None)

        def _init_fields(self):
            self.ON_PREPARE = "onPrepare()"
            if "androidMediaPlayerWrapperListener" not in vars(self): self.androidMediaPlayerWrapperListener = None
        

        @java_hints(androidMediaPlayerWrapperListener="AndroidMediaPlayerWrapperListener")
        def __init__(self, androidMediaPlayerWrapperListener):
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnPreparedListener._java_defaults(self)
            super(AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnPreparedListener, self).__init__()
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnPreparedListener._init_fields(self)
            self.androidMediaPlayerWrapperListener = androidMediaPlayerWrapperListener
        

        @java_hints(mp="MediaPlayer")
        def onPrepared(self, mp):
            from ab.javax.microedition.media.PlayerListener import PlayerListener
            from ab.android.media.MediaPlayer import MediaPlayer
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            logUtil.putF(commonStrings.START, self, self.ON_PREPARE)
            self.androidMediaPlayerWrapperListener.androidMediaPlayerWrapper.update(PlayerListener.DEVICE_AVAILABLE)
    @java_inherited_overloads
    class AndroidMediaPlayerOnErrorListener(MediaPlayerOnErrorListener):
        def _java_defaults(self):
            vars(self).setdefault("ON_ERROR", None)
            vars(self).setdefault("androidMediaPlayerWrapperListener", None)

        def _init_fields(self):
            self.ON_ERROR = "onError()"
            if "androidMediaPlayerWrapperListener" not in vars(self): self.androidMediaPlayerWrapperListener = None
        

        @java_hints(androidMediaPlayerWrapperListener="AndroidMediaPlayerWrapperListener")
        def __init__(self, androidMediaPlayerWrapperListener):
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnErrorListener._java_defaults(self)
            super(AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnErrorListener, self).__init__()
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnErrorListener._init_fields(self)
            self.androidMediaPlayerWrapperListener = androidMediaPlayerWrapperListener
        

        @java_hints(mp="MediaPlayer", what="int", extra="int")
        def onError(self, mp, what, extra):
            from ab.javax.microedition.media.PlayerListener import PlayerListener
            from ab.android.media.MediaPlayer import MediaPlayer
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.logic.string.StringMaker import StringMaker
            from ab.org.allbinary.string.CommonLabels import CommonLabels
            logUtil = LogUtil.getInstance()
            logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append("What: ").appendint(what).append(" Extra: ").appendint(extra)), self, self.ON_ERROR)
            self.androidMediaPlayerWrapperListener.androidMediaPlayerWrapper.update(PlayerListener.ERROR)
            return True
    @java_inherited_overloads
    class AndroidMediaPlayerOnCompletionListener(MediaPlayerOnCompletionListener):
        def _java_defaults(self):
            vars(self).setdefault("ON_COMPLETE", None)
            vars(self).setdefault("androidMediaPlayerWrapperListener", None)

        def _init_fields(self):
            self.ON_COMPLETE = "onComplete()"
            if "androidMediaPlayerWrapperListener" not in vars(self): self.androidMediaPlayerWrapperListener = None
        

        @java_hints(androidMediaPlayerWrapperListener="AndroidMediaPlayerWrapperListener")
        def __init__(self, androidMediaPlayerWrapperListener):
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnCompletionListener._java_defaults(self)
            super(AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnCompletionListener, self).__init__()
            AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnCompletionListener._init_fields(self)
            self.androidMediaPlayerWrapperListener = androidMediaPlayerWrapperListener
        

        @java_hints(mp="MediaPlayer")
        def onCompletion(self, mp):
            from ab.javax.microedition.media.PlayerListener import PlayerListener
            from ab.android.media.MediaPlayer import MediaPlayer
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            logUtil.putF(commonStrings.START, self, self.ON_COMPLETE)
            self.androidMediaPlayerWrapperListener.androidMediaPlayerWrapper.update(PlayerListener.END_OF_MEDIA)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.androidMediaPlayerWrapper = AndroidMediaPlayerWrapper.NULL_ANDROID_MEDIA_PLAYER_WRAPPER
        self.mOnBufferingUpdateListener = java_new_inner(self, AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnBufferingUpdateListener, self)
        self.mOnPreparedListener = java_new_inner(self, AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnPreparedListener, self)
        self.mOnErrorListener = java_new_inner(self, AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnErrorListener, self)
        self.mOnCompletionListener = java_new_inner(self, AndroidMediaPlayerWrapperListener.AndroidMediaPlayerOnCompletionListener, self)
    

    @java_hints(androidMediaPlayerWrapper="AndroidMediaPlayerWrapper")
    def __init__(self, androidMediaPlayerWrapper):
        from ab.android.media.MediaPlayer import MediaPlayer
        AndroidMediaPlayerWrapperListener._init_fields(self)
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
            self.androidMediaPlayerWrapper = androidMediaPlayerWrapper
            mediaPlayer = androidMediaPlayerWrapper.getMediaPlayer()
            mediaPlayer.setOnCompletionListener(self.mOnCompletionListener)
            mediaPlayer.setOnBufferingUpdateListener(self.mOnBufferingUpdateListener)
            mediaPlayer.setOnPreparedListener(self.mOnPreparedListener)
            mediaPlayer.setOnErrorListener(self.mOnErrorListener)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
# from javax.microedition.media.PlayerListener import PlayerListener
# from android.media.MediaPlayer import MediaPlayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.media.audio.AndroidMediaPlayerWrapper import AndroidMediaPlayerWrapper


