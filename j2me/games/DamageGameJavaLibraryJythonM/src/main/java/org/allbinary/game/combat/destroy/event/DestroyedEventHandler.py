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
# package org.allbinary.game.combat.destroy.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class DestroyedEventHandler(BasicEventHandler):
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        with DestroyedEventHandler._lock:
            return DestroyedEventHandler._getInstance_unlocked()

    @staticmethod
    def _getInstance_unlocked():
        return DestroyedEventHandler.instance
    

    def __init__(self):
        DestroyedEventHandler._java_defaults(self)
        super(DestroyedEventHandler, self).__init__()
        DestroyedEventHandler._init_fields(self)
    

    def addListener(self, collidableDestroyableDamageableLayer):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        if not (self.list_.contains(collidableDestroyableDamageableLayer)):
            self.list_.add(collidableDestroyableDamageableLayer)
    

    def removeAllListeners(self):
        with self._lock:
            return DestroyedEventHandler.__dict__["_removeAllListeners_unlocked"].__get__(self, DestroyedEventHandler)()

    def _removeAllListeners_unlocked(self):
        self.list_.clear()
        java_super_call(super(DestroyedEventHandler, self), "removeAllListeners")
    

    def removeListener(self, eventListenerInterface):
        with self._lock:
            return DestroyedEventHandler.__dict__["_removeListener_unlocked"].__get__(self, DestroyedEventHandler)(eventListenerInterface)

    def _removeListener_unlocked(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        self.list_.remove(eventListenerInterface)
        java_super_call(super(DestroyedEventHandler, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    def fireEvent(self, eventObject):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            try:
                collidableDestroyableDamageableLayer = self.list_.objectArray[index]
                collidableDestroyableDamageableLayer.onDestroyed(eventObject)
            except Exception as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(DestroyedEventHandler, self), "fireEvent", eventObject)
    

    # throws Exception
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        destroyedEventListenerInterface = eventListenerInterface
        destroyedEventListenerInterface.onDestroyed(eventObject)
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _DestroyedEventHandler_instance():
    return DestroyedEventHandler()

lazy_static(DestroyedEventHandler, "instance", _DestroyedEventHandler_instance)

