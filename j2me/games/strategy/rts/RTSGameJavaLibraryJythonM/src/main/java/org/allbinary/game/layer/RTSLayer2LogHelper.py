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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class RTSLayer2LogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return RTSLayer2LogHelper.instance
    

    def steeringUp(self, pathFindingLayerInterface):
        pass
    

    def steeringFireOrStop(self, pathFindingLayerInterface):
        pass
    

    def buildingAbove(self, pathFindingLayerInterface):
        pass
    

    def buildingChaseLeft(self, pathFindingLayerInterface, angle):
        pass
    

    def buildingChaseRight(self, pathFindingLayerInterface, angle):
        pass
    

    def buildingDown(self, pathFindingLayerInterface):
        pass
    

    def buildingChaseDown(self, pathFindingLayerInterface, angle):
        pass
    

    def buildingChaseUp(self, pathFindingLayerInterface, angle):
        pass
    

    def buildingLeft(self):
        pass
    

    def buildingRight(self):
        pass


def _RTSLayer2LogHelper_instance():
    return RTSLayer2LogHelper()

lazy_static(RTSLayer2LogHelper, "instance", _RTSLayer2LogHelper_instance)

