# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.terrain

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.game.terrain.TerrainEventListenerInterface import TerrainEventListenerInterface


class TerrainEventListener(TerrainEventListenerInterface):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()

    def __init__(self):
        TerrainEventListener._init_fields(self)
    

    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    def onTerrainEvent(self, terrainEvent):
        self.list_.clear()
        self.list_.add(terrainEvent)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


