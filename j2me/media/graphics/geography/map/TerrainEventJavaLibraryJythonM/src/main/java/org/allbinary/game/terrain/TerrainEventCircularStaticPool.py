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
# package org.allbinary.game.terrain

from __future__ import absolute_import, division, print_function, unicode_literals

import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TerrainEventCircularStaticPool(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool
        self.EVENT_POOL = AllBinaryEventCircularPool(20)

    def __init__(self):
        TerrainEventCircularStaticPool._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TerrainEventCircularStaticPool.instance
    

    def init(self):
        from ab.org.allbinary.game.terrain.TerrainEventFactory import TerrainEventFactory
        self.EVENT_POOL.initAllBinaryEventCircularPool(TerrainEventFactory())
    

    # throws Exception
    def getNext(self, basicTerrainInfo):
        with self._lock:
            return TerrainEventCircularStaticPool.__dict__["_getNext_unlocked"].__get__(self, TerrainEventCircularStaticPool)(basicTerrainInfo)

    def _getNext_unlocked(self, basicTerrainInfo):
        trackingEvent = self.EVENT_POOL.getNextInstance()
        trackingEvent.setBasicTerrainInfoForCircularStaticPool(basicTerrainInfo)
        return trackingEvent
# from org.allbinary.logic.util.event.AllBinaryEventCircularPool import AllBinaryEventCircularPool


def _TerrainEventCircularStaticPool_instance():
    return TerrainEventCircularStaticPool()

lazy_static(TerrainEventCircularStaticPool, "instance", _TerrainEventCircularStaticPool_instance)

