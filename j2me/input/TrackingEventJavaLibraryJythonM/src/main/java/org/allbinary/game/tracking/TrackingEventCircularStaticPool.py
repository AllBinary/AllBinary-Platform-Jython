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
# package org.allbinary.game.tracking

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TrackingEventCircularStaticPool(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool
        self.EVENT_POOL = AllBinaryEventCircularPool(20)

    def __init__(self):
        TrackingEventCircularStaticPool._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TrackingEventCircularStaticPool.instance
    

    def init(self):
        from ab.org.allbinary.game.tracking.TrackingEventFactory import TrackingEventFactory
        self.EVENT_POOL.initAllBinaryEventCircularPool(TrackingEventFactory())
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def getNextInstance(self, layerInterface):
        with self._lock:
            return TrackingEventCircularStaticPool.__dict__["_getNextInstance_unlocked"].__get__(self, TrackingEventCircularStaticPool)(layerInterface)

    @java_hints(layerInterface="AllBinaryLayer")
    def _getNextInstance_unlocked(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        trackingEvent = self.EVENT_POOL.getNextInstance()
        trackingEvent.setLayerInterfaceForCircularStaticPool(layerInterface)
        return trackingEvent
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool


def _TrackingEventCircularStaticPool_instance():
    return TrackingEventCircularStaticPool()

lazy_static(TrackingEventCircularStaticPool, "instance", _TrackingEventCircularStaticPool_instance)

