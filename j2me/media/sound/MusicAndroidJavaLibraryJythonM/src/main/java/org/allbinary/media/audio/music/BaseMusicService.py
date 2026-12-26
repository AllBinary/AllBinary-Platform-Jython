# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.audio.music

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import gc
import threading
from ab.android.app.Service import Service
from ab.org.allbinary.thread.ARunnable import ARunnable


@java_inherited_overloads
class BaseMusicService(Service):
    #A member class instead of a local class using the method's player and intent since most of the converted languages do not have local classes.
    @java_inherited_overloads
    class MusicRunnable(ARunnable):
        def _java_defaults(self):
            vars(self).setdefault("baseMusicService", None)
            vars(self).setdefault("player", None)
            vars(self).setdefault("intent", None)

        def _init_fields(self):
            if "baseMusicService" not in vars(self): self.baseMusicService = None
            if "player" not in vars(self): self.player = None
            if "intent" not in vars(self): self.intent = None
        

        @java_hints(baseMusicService="BaseMusicService", player="MediaPlayer", intent="Intent")
        def __init__(self, baseMusicService, player, intent):
            BaseMusicService.MusicRunnable._java_defaults(self)
            from ab.android.content.Intent import Intent
            from ab.android.media.MediaPlayer import MediaPlayer
            super(BaseMusicService.MusicRunnable, self).__init__()
            BaseMusicService.MusicRunnable._init_fields(self)
            self.baseMusicService = baseMusicService
            self.player = player
            self.intent = intent
        

        def run(self):
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStateStrings import CommonStateStrings
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            commonStateStrings = CommonStateStrings.getInstance()
            try:
                while java_predicate(self.player, "isPlaying"):
                    logUtil.putF(self.baseMusicService.WAITING_FOR_MUSIC_TO_END, self, commonStateStrings.ON_START_COMMAND)
                    time.sleep((1200) / 1000)
                self.baseMusicService.onStartCommandIntent(self.intent)
            except Exception as e:
                logUtil.put(commonStrings.EXCEPTION, self, commonStateStrings.ON_START_COMMAND, e)
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("commonStateStrings", None)
        vars(self).setdefault("ALREADY_PLAYING", None)
        vars(self).setdefault("WAITING_FOR_MUSIC_TO_END", None)
        vars(self).setdefault("player", None)
        vars(self).setdefault("songId", 0)
        vars(self).setdefault("leftVolume", 0)
        vars(self).setdefault("rightVolume", 0)

    def _init_fields(self):
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStateStrings import CommonStateStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonStateStrings = CommonStateStrings.getInstance()
        self.ALREADY_PLAYING = "This is one song per music service"
        self.WAITING_FOR_MUSIC_TO_END = "Waiting for music to end"
        self.player = NullAndroidCanvas.NULL_MEDIA_PLAYER
        self.songId = -1
        self.leftVolume = -1
        self.rightVolume = -1

    def __init__(self):
        BaseMusicService._java_defaults(self)
        super(BaseMusicService, self).__init__()
        BaseMusicService._init_fields(self)
    

    @java_hints(intent="Intent")
    def onBind(self, intent):
        from ab.android.content.Intent import Intent
        from ab.android.os.IBinder import IBinder
        self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.BIND)
        return None
    

    def onCreate(self):
        self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.CREATE)
    

    def onDestroy(self):
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.DESTROY)
        if self.player is not NullAndroidCanvas.NULL_MEDIA_PLAYER:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.PAUSE)
            self.player.stop()
            self.player.reset()
            self.player.release()
    

    def pause(self):
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        if self.player is not NullAndroidCanvas.NULL_MEDIA_PLAYER:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.PAUSE)
            self.player.pause()
    

    def resume(self):
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        if self.player is not NullAndroidCanvas.NULL_MEDIA_PLAYER and not (java_predicate(self.player, "isPlaying")):
            self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.RESUME)
            self.player.start()
    

    def start(self):
        from ab.android.media.MediaPlayer import MediaPlayer
        self.player = MediaPlayer.create(self, self.songId)
        self.player.setVolume((float(self.leftVolume)) / 100.0, (float(self.rightVolume)) / 100.0)
        self.player.setLooping(False)
        self.player.start()
    

    @java_hints(intent="Intent", startid="int")
    def onStart(self, intent, startid):
        from ab.android.content.Intent import Intent
        self.onStartCommandIntent(intent)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.START)
    

    @java_hints(intent="Intent", flags="int", startId="int")
    def onStartCommand(self, intent, flags, startId):
        from ab.android.content.Intent import Intent
        self.onStartCommandIntent(intent)
        return Service.START_STICKY
    

    @java_hints(intent="Intent")
    def onStartCommandIntent(self, intent):
        from ab.org.allbinary.media.audio.music.MusicStrings import MusicStrings
        from ab.android.content.Intent import Intent
        from ab.android.media.MediaPlayer import MediaPlayer
        from ab.org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(self.commonStrings.START, self, self.commonStateStrings.ON_START_COMMAND)
        musicStrings = MusicStrings.getInstance()
        if intent is not None:
            command = intent.getIntExtra(self.commonStateStrings.ON_START_COMMAND, -1)
            self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().COMMAND_LABEL,)][0] is not None else "null") + unicode(command), self, self.commonStateStrings.ON_START_COMMAND)
            if command == 1:
                self.pause()
                return
            elif command == 2:
                self.resume()
                return
            else:
                self.songId = intent.getIntExtra(musicStrings.SONG_EXTRA, -1)
                self.leftVolume = intent.getIntExtra(musicStrings.LEFT_VOLUME, -1)
                self.rightVolume = intent.getIntExtra(musicStrings.RIGHT_VOLUME, -1)
        else:
            raise RuntimeError("Started service without intent")
        if self.songId != -1:
            __import__("ab.java.lang.System", fromlist=["System"]).System.gc()
            if self.player is not NullAndroidCanvas.NULL_MEDIA_PLAYER and java_predicate(self.player, "isPlaying"):
                player = self.player
                self.logUtil.putF(self.ALREADY_PLAYING, self, self.commonStateStrings.ON_START_COMMAND)
                runnable = BaseMusicService.MusicRunnable(self, player, intent)
                thread = JavaThread(target=runnable.run)
                thread.start()
                return
            self.start()
# from android.content.Intent import Intent
# from android.media.MediaPlayer import MediaPlayer
# from android.os.IBinder import IBinder
# from org.allbinary.android.NullAndroidCanvas import NullAndroidCanvas
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStateStrings import CommonStateStrings
# from org.allbinary.string.CommonStrings import CommonStrings


