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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler


@java_inherited_overloads
class DestroyedEventHandler(BasicEventHandler):
    CLASS_LOCK_OBJECT = None
    instance = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("list_", None)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        with java_monitor(DestroyedEventHandler.CLASS_LOCK_OBJECT):
            return DestroyedEventHandler.instance
    

    def __init__(self):
        DestroyedEventHandler._java_defaults(self)
        super(DestroyedEventHandler, self).__init__()
        DestroyedEventHandler._init_fields(self)
    

    @java_hints(collidableDestroyableDamageableLayer="CollidableDestroyableDamageableLayer")
    def addListener(self, collidableDestroyableDamageableLayer):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        if not (self.list_.contains(collidableDestroyableDamageableLayer)):
            self.list_.add(collidableDestroyableDamageableLayer)
    

    def removeAllListeners(self):
        with java_monitor(self.lockObject):
            self.list_.clear()
            java_super_call(super(DestroyedEventHandler, self), "removeAllListeners")
    

    @java_hints(eventListenerInterface="EventListenerInterface")
    def removeListener(self, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        with java_monitor(self.lockObject):
            self.list_.remove(eventListenerInterface)
            java_super_call(super(DestroyedEventHandler, self), "removeListener", eventListenerInterface)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject")
    def fireEvent(self, eventObject):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        index = self.list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            try:
                collidableDestroyableDamageableLayer = self.list_.objectArray[index]
                collidableDestroyableDamageableLayer.onDestroyed(eventObject)
            except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
                self.logUtil.put(self.commonStrings.EXCEPTION, self, EventStrings.getInstance().FIRE_EVENT, e)
        java_super_call(super(DestroyedEventHandler, self), "fireEvent", eventObject)
    

    # throws Exception
    @java_hints(eventObject="AllBinaryEventObject", eventListenerInterface="EventListenerInterface")
    def process(self, eventObject, eventListenerInterface):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
        destroyedEventListenerInterface = eventListenerInterface
        destroyedEventListenerInterface.onDestroyed(eventObject)
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventListenerInterface import EventListenerInterface
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _DestroyedEventHandler_CLASS_LOCK_OBJECT():
    from ab.org.allbinary.thread.SynchObject import SynchObject
    return SynchObject()

lazy_static(DestroyedEventHandler, "CLASS_LOCK_OBJECT", _DestroyedEventHandler_CLASS_LOCK_OBJECT)

def _DestroyedEventHandler_instance():
    return DestroyedEventHandler()

lazy_static(DestroyedEventHandler, "instance", _DestroyedEventHandler_instance)

