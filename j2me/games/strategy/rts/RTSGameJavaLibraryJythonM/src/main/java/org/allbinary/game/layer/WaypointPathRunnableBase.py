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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(isRunning="bool")
    def setRunning(self, isRunning):
        self.runningP = isRunning
    

    # throws Exception
    @java_hints(thread="JavaThread")
    def setThread(self, thread):
        pass
    

    @java_hints(waypointLayer="PathFindingLayerInterface")
    def setTargetLayer(self, waypointLayer):
        self.targetPathFindingLayer = waypointLayer
        self.setPriority()
    

    def setPriority(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        pathFindingLayer = self.pathFindingLayer
        targetLayer = self.targetPathFindingLayer
        if targetLayer is not None:
            distance = self.layerDistanceUtil.getDistance(targetLayer, pathFindingLayer)
            distanceCategory = java_idiv(distance, 70)
            self.priorityP = distanceCategory
    

    def getTargetLayer(self):
        return self.targetPathFindingLayer
    

    @java_hints(unitLayer="PathFindingLayerInterface")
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


