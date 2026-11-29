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
# package org.allbinary.game.layer.waypoint

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class WaypointRunnableLogHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return WaypointRunnableLogHelper.instance
    

    def start(self, pathFindingLayerInterface):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
    

    def end(self, pathFindingLayerInterface):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        pass
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface


def _WaypointRunnableLogHelper_instance():
    return WaypointRunnableLogHelper()

lazy_static(WaypointRunnableLogHelper, "instance", _WaypointRunnableLogHelper_instance)

