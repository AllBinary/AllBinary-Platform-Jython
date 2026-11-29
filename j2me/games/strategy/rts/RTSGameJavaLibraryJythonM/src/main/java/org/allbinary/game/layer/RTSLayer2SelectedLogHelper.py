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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.RTSLayer2LogHelper import RTSLayer2LogHelper


@java_inherited_overloads
class RTSLayer2SelectedLogHelper(RTSLayer2LogHelper):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("TRACK_TO_FIRE_OR_MOVE", None)
        vars(self).setdefault("BUILDING_CHASE", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.TRACK_TO_FIRE_OR_MOVE = "trackTo:fireOrMove"
        self.BUILDING_CHASE = "buildingChase"

    def __init__(self):
        RTSLayer2SelectedLogHelper._java_defaults(self)
        super(RTSLayer2SelectedLogHelper, self).__init__()
        RTSLayer2SelectedLogHelper._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RTSLayer2SelectedLogHelper.instanceC
    

    def steeringUp(self, pathFindingLayerInterface):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" steering - Up")), self, self.TRACK_TO_FIRE_OR_MOVE)
    

    def steeringFireOrStop(self, pathFindingLayerInterface):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" steering - Fire/All Stop")), self, self.TRACK_TO_FIRE_OR_MOVE)
    

    def buildingAbove(self, pathFindingLayerInterface):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" Building Above")), self, self.BUILDING_CHASE)
    

    def buildingChaseLeft(self, pathFindingLayerInterface, angle):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" steering - Going Left: ").appendint(angle)), self, self.BUILDING_CHASE)
    

    def buildingChaseRight(self, pathFindingLayerInterface, angle):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" steering - Going Right: ").appendint(angle)), self, self.BUILDING_CHASE)
    

    def buildingDown(self, pathFindingLayerInterface):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" Building Below")), self, self.BUILDING_CHASE)
    

    def buildingChaseDown(self, pathFindingLayerInterface, angle):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" steering - Going Down: ").appendint(angle)), self, self.BUILDING_CHASE)
    

    def buildingChaseUp(self, pathFindingLayerInterface, angle):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" steering - Going Up: ").appendint(angle)), self, self.BUILDING_CHASE)
    

    def buildingLeft(self, pathFindingLayerInterface):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" Building Left")), self, self.BUILDING_CHASE)
    

    def buildingRight(self, pathFindingLayerInterface):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(" Building Right")), self, self.BUILDING_CHASE)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _RTSLayer2SelectedLogHelper_instanceC():
    return RTSLayer2SelectedLogHelper()

lazy_static(RTSLayer2SelectedLogHelper, "instanceC", _RTSLayer2SelectedLogHelper_instanceC)

