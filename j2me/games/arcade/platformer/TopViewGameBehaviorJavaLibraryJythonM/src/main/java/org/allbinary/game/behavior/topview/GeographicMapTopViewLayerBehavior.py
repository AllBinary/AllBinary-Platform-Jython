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
# package org.allbinary.game.behavior.topview

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.behavior.topview.TopViewGameLayerBehavior import TopViewGameLayerBehavior


@java_inherited_overloads
class GeographicMapTopViewLayerBehavior(TopViewGameLayerBehavior):
    

    @java_hints(maxGravityActionIndex="int")
    def __init__(self, maxGravityActionIndex):
        super(GeographicMapTopViewLayerBehavior, self).__init__(maxGravityActionIndex)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer", x="int", y="int")
    def getGeographicMapCellPositionIfNotSolidBlockOrOffMapLocation(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer, x, y):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition", velocityProperties="VelocityProperties", layer="AllBinaryLayer")
    def getGeographicMapCellPositionIfNotSolidBlockOrOffMap(self, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition, velocityProperties, layer):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPositionList="BasicArrayList", velocityProperties="VelocityProperties", layer="AllBinaryLayer")
    def getGeographicMapCellPositionFromListIfNotSolidBlockOrOffMap(self, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPositionList, velocityProperties, layer):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    # throws Exception
    @java_hints(velocityProperties="VelocityProperties", geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition")
    def gravity(self, velocityProperties, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        pass
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer")
    def left(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        pass
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer", x="int", y="int")
    def move(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer, x, y):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        return False
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition", velocityProperties="VelocityProperties", layer="AllBinaryLayer", x="int", y="int")
    def moveAndLand(self, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition, velocityProperties, layer, x, y):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        pass
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer")
    def right(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        pass
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]")
    def hasSolidBlock(self, geographicMapInterfaceArray, geographicMapCellTypeArray):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellTypeFactory import BasicTopViewGeographicMapCellTypeFactory
        size = len(geographicMapInterfaceArray)
        basicTopViewGeographicMapCellTypeFactory = None
        for index in range(0, size):
            basicTopViewGeographicMapCellTypeFactory = geographicMapInterfaceArray[index].getGeographicMapCellTypeFactory()
            if basicTopViewGeographicMapCellTypeFactory.BLOCK_CELL_TYPE.isType(geographicMapCellTypeArray[index]):
                return True
        return False
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]")
    def isOffMap(self, geographicMapInterfaceArray, geographicMapCellTypeArray):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellTypeFactory import BasicTopViewGeographicMapCellTypeFactory
        size = len(geographicMapInterfaceArray)
        basicTopViewGeographicMapCellTypeFactory = None
        for index in range(0, size):
            basicTopViewGeographicMapCellTypeFactory = geographicMapInterfaceArray[index].getGeographicMapCellTypeFactory()
            if basicTopViewGeographicMapCellTypeFactory.OFF_MAP_CELL_TYPE.isType(geographicMapCellTypeArray[index]):
                return True
        return False
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellTypeFactory import BasicTopViewGeographicMapCellTypeFactory
# from org.allbinary.util.BasicArrayList import BasicArrayList


