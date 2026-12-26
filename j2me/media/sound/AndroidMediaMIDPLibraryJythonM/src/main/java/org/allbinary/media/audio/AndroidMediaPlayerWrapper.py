# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.media.audio

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.audio.BasicPlayer import BasicPlayer


@java_inherited_overloads
class AndroidMediaPlayerWrapper(BasicPlayer):
    NULL_ANDROID_MEDIA_PLAYER_WRAPPER = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("mediaPlayer", None)

    def _init_fields(self):
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.mediaPlayer = NullAndroidCanvas.NULL_MEDIA_PLAYER
    

    @staticmethod
    def createPlayerWrapper():
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            return AndroidMediaPlayerWrapper(StringUtil.getInstance().EMPTY_STRING)
        except Exception as e:
            raise RuntimeError()
    

    @java_hints(resource="str")
    def __init__(self, resource):
        AndroidMediaPlayerWrapper._java_defaults(self)
        from ab.android.media.MediaPlayer import MediaPlayer
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        super(AndroidMediaPlayerWrapper, self).__init__()
        AndroidMediaPlayerWrapper._init_fields(self)
        try:
            if resource == StringUtil.getInstance().EMPTY_STRING:
                pass
            else:
                resourceUtil = ResourceUtil.getInstance()
                mediaPlayer = MediaPlayer.create(resourceUtil.getContext(), int(resourceUtil.getResourceId(resource)))
                if mediaPlayer is None:
                    raise Exception(unicode(StringMaker().append("Failed to create media player for: ").append(resource).append(" with id: ").append(unicode(resourceUtil.getResourceId(resource)))))
                self.setMediaPlayer(mediaPlayer)
                self.mediaPlayer.setLooping(False)
        except Exception as e:
            self.logUtil.put((self.commonStrings.EXCEPTION_LABEL if self.commonStrings.EXCEPTION_LABEL is not None else "null") + (resource if resource is not None else "null"), self, self.commonStrings.CONSTRUCTOR, e)
            raise e
    

    @java_hints(count="int")
    def setLoopCount(self, count):
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        java_super_call(super(AndroidMediaPlayerWrapper, self), "setLoopCount", count)
        if self.mediaPlayer is not NullAndroidCanvas.NULL_MEDIA_PLAYER and self.mediaPlayer is not None:
            if count == 0:
                self.mediaPlayer.setLooping(False)
            else:
                pass
    

    @java_hints(playerListener="PlayerListener")
    def addPlayerListener(self, playerListener):
        with self._lock:
            return AndroidMediaPlayerWrapper.__dict__["_addPlayerListener_unlocked"].__get__(self, AndroidMediaPlayerWrapper)(playerListener)

    @java_hints(playerListener="PlayerListener")
    def _addPlayerListener_unlocked(self, playerListener):
        from ab.javax.microedition.media.PlayerListener import PlayerListener
        java_super_call(super(AndroidMediaPlayerWrapper, self), "addPlayerListener", playerListener)
    

    @java_hints(playerListener="PlayerListener")
    def removePlayerListener(self, playerListener):
        from ab.javax.microedition.media.PlayerListener import PlayerListener
        java_super_call(super(AndroidMediaPlayerWrapper, self), "removePlayerListener", playerListener)
    

    def getState(self):
        from ab.javax.microedition.media.Player import Player
        if java_predicate(self.mediaPlayer, "isPlaying"):
            return Player.STARTED
        else:
            return Player.PREFETCHED
    

    def close(self):
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        try:
            self.mediaPlayer.release()
            self.mediaPlayer = NullAndroidCanvas.NULL_MEDIA_PLAYER
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CLOSE, e)
    

    # throws MediaException
    def start(self):
        with self._lock:
            return AndroidMediaPlayerWrapper.__dict__["_start_unlocked"].__get__(self, AndroidMediaPlayerWrapper)()

    def _start_unlocked(self):
        from ab.javax.microedition.media.MediaException import MediaException
        try:
            if java_predicate(self.mediaPlayer, "isPlaying"):
                self.mediaPlayer.pause()
                self.mediaPlayer.seekTo(0)
            self.mediaPlayer.start()
            java_super_call(super(AndroidMediaPlayerWrapper, self), "start")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.START_METHOD_NAME, e)
    

    # throws MediaException
    def stop(self):
        with self._lock:
            return AndroidMediaPlayerWrapper.__dict__["_stop_unlocked"].__get__(self, AndroidMediaPlayerWrapper)()

    def _stop_unlocked(self):
        from ab.javax.microedition.media.MediaException import MediaException
        try:
            self.mediaPlayer.stop()
            self.mediaPlayer.prepare()
            java_super_call(super(AndroidMediaPlayerWrapper, self), "stop")
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "stop", e)
    

    @java_hints(event="str")
    def update(self, event):
        from ab.javax.microedition.media.PlayerListener import PlayerListener
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.logUtil.putF("LineEvent: " + (event if event is not None else "null"), self, self.commonStrings.UPDATE)
        size = self.listenersList.size()
        for index in range(0, size):
            listener = self.listenersList.objectArray[index]
            listener.playerUpdate(self, event, NullUtil.getInstance().NULL_OBJECT)
    

    @java_hints(leftVolume="int", rightVolume="int")
    def setVolume(self, leftVolume, rightVolume):
        self.mediaPlayer.setVolume((float(leftVolume)) / 100.0, (float(rightVolume)) / 100.0)
    

    def getDuration(self):
        return int(self.mediaPlayer.getDuration())
    

    @java_hints(mediaPlayer="MediaPlayer")
    def setMediaPlayer(self, mediaPlayer):
        from ab.android.media.MediaPlayer import MediaPlayer
        self.mediaPlayer = mediaPlayer
    

    def getMediaPlayer(self):
        from ab.android.media.MediaPlayer import MediaPlayer
        return self.mediaPlayer
# from javax.microedition.media.MediaException import MediaException
# from javax.microedition.media.Player import Player
# from javax.microedition.media.PlayerListener import PlayerListener
# from android.media.MediaPlayer import MediaPlayer
# from org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _AndroidMediaPlayerWrapper_NULL_ANDROID_MEDIA_PLAYER_WRAPPER():
    return AndroidMediaPlayerWrapper.createPlayerWrapper()

lazy_static(AndroidMediaPlayerWrapper, "NULL_ANDROID_MEDIA_PLAYER_WRAPPER", _AndroidMediaPlayerWrapper_NULL_ANDROID_MEDIA_PLAYER_WRAPPER)

