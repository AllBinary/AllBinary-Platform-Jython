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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.waypoint.WaypointRunnableLogHelper import WaypointRunnableLogHelper


@java_inherited_overloads
class WaypointRunnableSelectedLogHelper(WaypointRunnableLogHelper):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        WaypointRunnableSelectedLogHelper._java_defaults(self)
        super(WaypointRunnableSelectedLogHelper, self).__init__()
        WaypointRunnableSelectedLogHelper._init_fields(self)
    

    @staticmethod
    def getInstance():
        return WaypointRunnableSelectedLogHelper.instanceC
    

    def start(self, pathFindingLayerInterface):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(self.commonStrings.START_RUNNABLE)), self, self.commonStrings.RUN)
    

    def end(self, pathFindingLayerInterface):
        from ab.org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(pathFindingLayerInterface.getName()).append(self.commonStrings.END_RUNNABLE)), self, self.commonStrings.RUN)
# from org.allbinary.game.layer.PathFindingLayerInterface import PathFindingLayerInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker


def _WaypointRunnableSelectedLogHelper_instanceC():
    return WaypointRunnableSelectedLogHelper()

lazy_static(WaypointRunnableSelectedLogHelper, "instanceC", _WaypointRunnableSelectedLogHelper_instanceC)

