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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class TerrainEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("basicTerrainInfo", None)

    def _init_fields(self):
        self.basicTerrainInfo = BasicTerrainInfo.NULL_BASIC_TERRAIN_INFO
    

    def __init__(self, basicTerrainInfo):
        TerrainEvent._java_defaults(self)
        super(TerrainEvent, self).__init__(basicTerrainInfo)
        TerrainEvent._init_fields(self)
        self.setBasicTerrainInfo(self.basicTerrainInfo)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("TerrainEvent: \n")
        stringBuffer.append("LayerInterface: ")
        stringBuffer.append(unicode(self.basicTerrainInfo))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def getBasicTerrainInfo(self):
        return self.basicTerrainInfo
    

    def setBasicTerrainInfo(self, basicTerrainInfo):
        self.basicTerrainInfo = basicTerrainInfo
    

    def setBasicTerrainInfoForCircularStaticPool(self, basicTerrainInfo):
        self.basicTerrainInfo = basicTerrainInfo
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
from ab.org.allbinary.game.terrain.BasicTerrainInfo import BasicTerrainInfo


