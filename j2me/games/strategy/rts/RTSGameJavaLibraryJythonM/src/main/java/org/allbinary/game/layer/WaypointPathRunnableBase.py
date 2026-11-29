# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_divide
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.thread.PriorityRunnable import PriorityRunnable
from ab.org.allbinary.thread.RunnableInterface import RunnableInterface


class WaypointPathRunnableBase(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(RunnableInterface, PriorityRunnable))

    def _init_fields(self):
        from ab.org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
        self.layerDistanceUtil = LayerDistanceUtil.getInstance()
        self.pathFindingLayer = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
        self.targetPathFindingLayer = NullPathFindingLayer.NULL_PATH_FINDING_LAYER
        self.priorityP = 2147483647
        if "runningP" not in vars(self): self.runningP = False

    def __init__(self):
        WaypointPathRunnableBase._init_fields(self)
    

    def isRunning(self):
        return self.runningP
    

    def setRunning(self, isRunning):
        self.runningP = isRunning
    

    # throws Exception
    def setThread(self, thread):
        pass
    

    def setTargetLayer(self, waypointLayer):
        self.targetPathFindingLayer = waypointLayer
        self.setPriority()
    

    def setPriority(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        pathFindingLayer = self.pathFindingLayer
        targetLayer = self.targetPathFindingLayer
        if targetLayer is not None:
            distance = self.layerDistanceUtil.getDistance(targetLayer, pathFindingLayer)
            distanceCategory = int(distance / 70)
            self.priorityP = distanceCategory
    

    def getTargetLayer(self):
        return self.targetPathFindingLayer
    

    def setUnitLayer(self, unitLayer):
        self.pathFindingLayer = unitLayer
    

    def getPriority(self):
        return self.priorityP
    

    def isDone(self):
        return True
    

    def run(self):
        pass
    

    def reset(self):
        pass
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.math.LayerDistanceUtil import LayerDistanceUtil
from ab.org.allbinary.game.layer.NullPathFindingLayer import NullPathFindingLayer


