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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicTerrainInfo(object):
    NULL_BASIC_TERRAIN_INFO = None

    def _init_fields(self):
        if "angle" not in vars(self): self.angle = None
    

    def __init__(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        BasicTerrainInfo._init_fields(self)
        self.angle = angle
    

    def getAngle(self):
        from ab.org.allbinary.math.Angle import Angle
        return self.angle
    

    def setAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        self.angle = angle
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory


def _BasicTerrainInfo_NULL_BASIC_TERRAIN_INFO():
    from ab.org.allbinary.math.AngleFactory import AngleFactory
    return BasicTerrainInfo(AngleFactory.getInstance().NOT_ANGLE)

lazy_static(BasicTerrainInfo, "NULL_BASIC_TERRAIN_INFO", _BasicTerrainInfo_NULL_BASIC_TERRAIN_INFO)

