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
# package org.allbinary.game.input.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameKeyEventHandler(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.pressGameKeyEventHandler = PressGameKeyEventHandler.getInstance()
        self.upGameKeyEventHandler = UpGameKeyEventHandler.getInstance()
        self.downGameKeyEventHandler = DownGameKeyEventHandler.getInstance()

    def __init__(self):
        GameKeyEventHandler._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameKeyEventHandler.instance
    

    def removeAllListeners(self):
        with java_monitor(self.lockObject):
            self.pressGameKeyEventHandler.removeAllListeners()
            self.upGameKeyEventHandler.removeAllListeners()
            self.downGameKeyEventHandler.removeAllListeners()
    

    @java_hints(eventListenerInterface="EventListenerInterface", playerInputId="int")
    def addListenerForPlayer(self, eventListenerInterface, playerInputId):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.logUtil.putF(unicode(eventListenerInterface), self, self.commonStrings.ADD_LISTENER)
        self.pressGameKeyEventHandler.addListenerSingleThreaded(eventListenerInterface)
        self.upGameKeyEventHandler.getInstanceForPlayer(playerInputId).addListenerSingleThreaded(eventListenerInterface)
        self.downGameKeyEventHandler.getInstanceForPlayer(playerInputId).addListenerSingleThreaded(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def addListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.logUtil.putF(unicode(eventListenerInterface), self, self.commonStrings.ADD_LISTENER)
        self.pressGameKeyEventHandler.addListenerSingleThreaded(eventListenerInterface)
        self.upGameKeyEventHandler.addListenerSingleThreaded(eventListenerInterface)
        self.downGameKeyEventHandler.addListenerSingleThreaded(eventListenerInterface)
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.logUtil.putF(unicode(eventListenerInterface), self, self.commonStrings.REMOVE_LISTENER)
        self.pressGameKeyEventHandler.removeListenerSingleThreaded(eventListenerInterface)
        self.upGameKeyEventHandler.removeListenerSingleThreaded(eventListenerInterface)
        self.downGameKeyEventHandler.removeListenerSingleThreaded(eventListenerInterface)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject
from ab.org.allbinary.game.input.event.PressGameKeyEventHandler import PressGameKeyEventHandler
from ab.org.allbinary.game.input.event.UpGameKeyEventHandler import UpGameKeyEventHandler
from ab.org.allbinary.game.input.event.DownGameKeyEventHandler import DownGameKeyEventHandler


def _GameKeyEventHandler_instance():
    return GameKeyEventHandler()

lazy_static(GameKeyEventHandler, "instance", _GameKeyEventHandler_instance)

