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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.javax.microedition.media.Player import Player
from ab.org.allbinary.media.audio.TimeBaseInterface import TimeBaseInterface
from ab.org.allbinary.media.audio.Controllable2 import Controllable2


#BasicPlayerMIDP2JavaLibrary
class BasicPlayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Player, TimeBaseInterface, Controllable2))
    CONTROL_TYPE = "ToneControl"
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.lockObject = object()
        self.listenersList = BasicArrayListD()
        if "timeBase" not in vars(self): self.timeBase = None
        if "stateP" not in vars(self): self.stateP = 0
        if "loopCountP" not in vars(self): self.loopCountP = 0
    

    def __init__(self):
        BasicPlayer._init_fields(self)
        self.setLoopCount(0)
        self.setState(Player.UNREALIZED)
    

    def getContentType(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(controlType="str")
    def getControl(self, controlType):
        from ab.org.allbinary.media.audio.NullControl import NullControl
        from ab.javax.microedition.media.Control import Control
        return NullControl()
    

    def getControls(self):
        from ab.javax.microedition.media.Control import Control
        return [None] * (0)
    

    def close(self):
        pass
    

    @java_hints(playerListener="PlayerListener")
    def addPlayerListener(self, playerListener):
        from ab.javax.microedition.media.PlayerListener import PlayerListener
        with java_monitor(self.lockObject):
            if not (self.listenersList.contains(playerListener)):
                self.listenersList.add(playerListener)
    

    @java_hints(playerListener="PlayerListener")
    def removePlayerListener(self, playerListener):
        from ab.javax.microedition.media.PlayerListener import PlayerListener
        self.listenersList.remove(playerListener)
    

    def getState(self):
        return self.stateP
    

    @java_hints(state="int")
    def setState(self, state):
        with java_monitor(self.lockObject):
            self.stateP = state
    

    def getDuration(self):
        return 0
    

    def getMediaTime(self):
        return 0
    

    def getTimeBase(self):
        from ab.javax.microedition.media.TimeBase import TimeBase
        return self.timeBase
    

    @java_hints(timeBase="TimeBase")
    def setTimeBase(self, timeBase):
        from ab.javax.microedition.media.TimeBase import TimeBase
        with java_monitor(self.lockObject):
            self.timeBase = timeBase
    

    def deallocate(self):
        pass
    

    # throws MediaException
    def prefetch(self):
        from ab.javax.microedition.media.MediaException import MediaException
        pass
    

    # throws MediaException
    def realize(self):
        from ab.javax.microedition.media.MediaException import MediaException
        pass
    

    @java_hints(count="int")
    def setLoopCount(self, count):
        with java_monitor(self.lockObject):
            self.loopCountP = count
    

    def getLoopCount(self):
        return self.loopCountP
    

    # throws MediaException
    @java_hints(now="long")
    def setMediaTime(self, now):
        from ab.javax.microedition.media.MediaException import MediaException
        with java_monitor(self.lockObject):
            return 0
    

    # throws MediaException
    def start(self):
        from ab.javax.microedition.media.MediaException import MediaException
        with java_monitor(self.lockObject):
            self.setState(Player.STARTED)
    

    # throws MediaException
    def stop(self):
        from ab.javax.microedition.media.MediaException import MediaException
        with java_monitor(self.lockObject):
            self.setState(Player.PREFETCHED)
    

    @java_hints(leftVolume="int", rightVolume="int")
    def setVolume(self, leftVolume, rightVolume):
        pass
# from javax.microedition.media.Control import Control
# from javax.microedition.media.MediaException import MediaException
# from javax.microedition.media.PlayerListener import PlayerListener
# from javax.microedition.media.TimeBase import TimeBase
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


