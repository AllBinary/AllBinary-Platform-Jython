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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.media.Controllable import Controllable
from ab.javax.microedition.media.Player import Player


#BasicPlayerMIDP2
class PlayerComposite(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Controllable, Player))
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "player" not in vars(self): self.player = None
        self.timeElapsedHelper = TimeDelayHelper(0)
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
    

    @java_hints(player="Player", repeatTime="int")
    def __init__(self, player, repeatTime):
        PlayerComposite._init_fields(self)
        self.player = player
        self.timeElapsedHelper.delay = repeatTime
    

    @java_hints(playerListener="PlayerListener")
    def addPlayerListener(self, playerListener):
        with self._lock:
            return PlayerComposite.__dict__["_addPlayerListener_unlocked"].__get__(self, PlayerComposite)(playerListener)

    @java_hints(playerListener="PlayerListener")
    def _addPlayerListener_unlocked(self, playerListener):
        from ab.javax.microedition.media.PlayerListener import PlayerListener
        self.player.addPlayerListener(playerListener)
    

    @java_hints(playerListener="PlayerListener")
    def removePlayerListener(self, playerListener):
        from ab.javax.microedition.media.PlayerListener import PlayerListener
        self.player.removePlayerListener(playerListener)
    

    def close(self):
        self.player.close()
    

    def deallocate(self):
        self.player.deallocate()
    

    def getContentType(self):
        return self.player.getContentType()
    

    def getDuration(self):
        return self.player.getDuration()
    

    def getMediaTime(self):
        return self.player.getMediaTime()
    

    def getTimeBase(self):
        from ab.javax.microedition.media.TimeBase import TimeBase
        return (self.player).getTimeBase()
    

    # throws MediaException
    @java_hints(timeBase="TimeBase")
    def setTimeBase(self, timeBase):
        with self._lock:
            return PlayerComposite.__dict__["_setTimeBase_unlocked"].__get__(self, PlayerComposite)(timeBase)

    @java_hints(timeBase="TimeBase")
    def _setTimeBase_unlocked(self, timeBase):
        from ab.javax.microedition.media.MediaException import MediaException
        from ab.javax.microedition.media.TimeBase import TimeBase
        (self.player).setTimeBase(timeBase)
    

    def prefetch(self):
        try:
            self.player.prefetch()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "prefetch", e)
    

    def realize(self):
        try:
            self.player.realize()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "realize", e)
    

    def getState(self):
        return self.player.getState()
    

    @java_hints(count="int")
    def setLoopCount(self, count):
        self.player.setLoopCount(count)
    

    @java_hints(now="long")
    def setMediaTime(self, now):
        try:
            return self.player.setMediaTime(now)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "setMediaTime", e)
            return -1
    

    def start(self):
        try:
            if self.timeElapsedHelper.isTime(self.gameTickTimeDelayHelper.startTime):
                self.player.start()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.START_METHOD_NAME, e)
    

    def stop(self):
        try:
            self.player.stop()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "stop", e)
    

    @java_hints(controlType="str")
    def getControl(self, controlType):
        from ab.javax.microedition.media.Control import Control
        return self.player.getControl(controlType)
    

    def getControls(self):
        from ab.javax.microedition.media.Control import Control
        raise RuntimeError()
    

    @java_hints(leftVolume="int", rightVolume="int")
    def setVolume(self, leftVolume, rightVolume):
        controllable2 = (self.player)
        controllable2.setVolume(leftVolume, rightVolume)
    

    def getPlayerP(self):
        return self.player
# from javax.microedition.media.Control import Control
# from javax.microedition.media.MediaException import MediaException
# from javax.microedition.media.PlayerListener import PlayerListener
# from javax.microedition.media.TimeBase import TimeBase
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


