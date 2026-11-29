# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

import time
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.org.allbinary.game.layer.WaypointPathRunnableBase import WaypointPathRunnableBase


@java_inherited_overloads
class WaypointPathRunnable(WaypointPathRunnableBase):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        WaypointPathRunnable._java_defaults(self)
        super(WaypointPathRunnable, self).__init__()
        WaypointPathRunnable._init_fields(self)
    

    def run(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        try:
            self.pathFindingLayer.getWaypointRunnableLogHelper().start(self.pathFindingLayer)
            waypointBehavior = self.pathFindingLayer.getWaypointBehavior()
            geographicMapCellPosition = self.pathFindingLayer.getCurrentGeographicMapCellPosition()
            if geographicMapCellPosition is None:
                raise Exception("Should never be running here")
            waypointBehavior.setWaypointPathsList(self.targetPathFindingLayer.getWaypointBehavior().getWaypoint().getPathsListRunnable(geographicMapCellPosition))
            self.pathFindingLayer.getWaypointRunnableLogHelper().end(self.pathFindingLayer)
            time.sleep((15 + (self.priorityP * 2)) / 1000)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
            self.setRunning(False)
    

    def isDone(self):
        return True
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


