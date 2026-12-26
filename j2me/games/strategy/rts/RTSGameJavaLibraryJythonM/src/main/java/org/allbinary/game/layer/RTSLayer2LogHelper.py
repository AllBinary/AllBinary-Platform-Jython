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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RTSLayer2LogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return RTSLayer2LogHelper.instance
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface")
    def steeringUp(self, pathFindingLayerInterface):
        pass
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface")
    def steeringFireOrStop(self, pathFindingLayerInterface):
        pass
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface")
    def buildingAbove(self, pathFindingLayerInterface):
        pass
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface", angle="int")
    def buildingChaseLeft(self, pathFindingLayerInterface, angle):
        pass
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface", angle="int")
    def buildingChaseRight(self, pathFindingLayerInterface, angle):
        pass
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface")
    def buildingDown(self, pathFindingLayerInterface):
        pass
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface", angle="int")
    def buildingChaseDown(self, pathFindingLayerInterface, angle):
        pass
    

    @java_hints(pathFindingLayerInterface="PathFindingLayerInterface", angle="int")
    def buildingChaseUp(self, pathFindingLayerInterface, angle):
        pass
    

    def buildingLeft(self):
        pass
    

    def buildingRight(self):
        pass


def _RTSLayer2LogHelper_instance():
    return RTSLayer2LogHelper()

lazy_static(RTSLayer2LogHelper, "instance", _RTSLayer2LogHelper_instance)

