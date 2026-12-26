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
from ab.org.allbinary.game.behavior.topview.GeographicMapTopViewLayerBehavior import GeographicMapTopViewLayerBehavior


@java_inherited_overloads
class GeographicMapTopViewGameLayerBehavior2(GeographicMapTopViewLayerBehavior):
    def _java_defaults(self):
        vars(self).setdefault("gravityUtil", None)
        vars(self).setdefault("geographicMapBehavior", None)
        vars(self).setdefault("autoStepBlocks", False)
        vars(self).setdefault("offsetY", 0)
        vars(self).setdefault("previousGeographicMapCellPosition", None)

    def _init_fields(self):
        from ab.org.allbinary.media.graphics.geography.map.MultiGeographicMapBehavior import MultiGeographicMapBehavior
        from ab.org.allbinary.game.physics.acceleration.GravityUtil import GravityUtil
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        self.gravityUtil = GravityUtil.getInstance()
        self.geographicMapBehavior = MultiGeographicMapBehavior()
        if "autoStepBlocks" not in vars(self): self.autoStepBlocks = False
        if "offsetY" not in vars(self): self.offsetY = 0
        self.previousGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    @java_hints(maxGravityActionIndex="int", autoStepBlocks="bool", offsetY="int")
    def __init__(self, maxGravityActionIndex, autoStepBlocks, offsetY):
        GeographicMapTopViewGameLayerBehavior2._java_defaults(self)
        super(GeographicMapTopViewGameLayerBehavior2, self).__init__(maxGravityActionIndex)
        GeographicMapTopViewGameLayerBehavior2._init_fields(self)
        self.autoStepBlocks = autoStepBlocks
        self.offsetY = offsetY
    

    # throws Exception
    @java_hints(velocityProperties="VelocityProperties", geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition")
    def gravity(self, velocityProperties, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        if geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            self.geographicMapBehavior.getCellTypeAt(geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition)
            hasSolidBlock = self.hasSolidBlock(geographicMapInterfaceArray, geographicMapCellTypeArray)
            if not (hasSolidBlock):
                self.gravityUtil.process(velocityProperties, self.gravityUtil.GAME_GRAVITY_VELOCITY)
                velocityProperties.limitXYToForwardAndReverseMaxVelocity()
                self.gravity()
            else:
                pass
    _declared_gravity = gravity
    def gravity(self, *args, **kwargs):
        if len(args) + len(kwargs) == 4 and (kwargs or (True and (args[0] is None or any(base.__name__ == "VelocityProperties" for base in type(args[0]).__mro__)) and (args[1] is None or isinstance(args[1], list)) and (args[2] is None or isinstance(args[2], list)) and (args[3] is None or any(base.__name__ == "GeographicMapCellPosition" for base in type(args[3]).__mro__)))): return GeographicMapTopViewGameLayerBehavior2._declared_gravity(self, *args, **kwargs)
        return super(GeographicMapTopViewGameLayerBehavior2, self).gravity(*args, **kwargs)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", layer="AllBinaryLayer", x="int", y="int")
    def getPositionTopLeft(self, geographicMapInterfaceArray, layer, x, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        xCellPosition = layer.getXP() + (_jw if [_jw for _jw in (-x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        yCellPosition = layer.getYP() + (_jw if [_jw for _jw in (-y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return geographicMapInterfaceArray[0].getCellPositionAtXYNoThrow(xCellPosition, yCellPosition)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", layer="AllBinaryLayer", x="int", y="int")
    def getPositionTopRight(self, geographicMapInterfaceArray, layer, x, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        xCellPosition = layer.getXP() + (_jw if [_jw for _jw in (-x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) + layer.getWidth()
        yCellPosition = layer.getYP() + (_jw if [_jw for _jw in (-y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return geographicMapInterfaceArray[0].getCellPositionAtXYNoThrow(xCellPosition, yCellPosition)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", layer="AllBinaryLayer", x="int", y="int")
    def getPositionBottomLeft(self, geographicMapInterfaceArray, layer, x, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        xCellPosition = layer.getXP() + (_jw if [_jw for _jw in (-x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        yCellPosition = layer.getYP() + (_jw if [_jw for _jw in (-y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) + layer.getHeight()
        return geographicMapInterfaceArray[0].getCellPositionAtXYNoThrow(xCellPosition, yCellPosition)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", layer="AllBinaryLayer", x="int", y="int")
    def getPositionBottomRight(self, geographicMapInterfaceArray, layer, x, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        xCellPosition = layer.getXP() + (_jw if [_jw for _jw in (-x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) + layer.getWidth()
        yCellPosition = layer.getYP() + (_jw if [_jw for _jw in (-y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) + layer.getHeight()
        return geographicMapInterfaceArray[0].getCellPositionAtXYNoThrow(xCellPosition, yCellPosition)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", layer="AllBinaryLayer")
    def getLeftPosition(self, geographicMapInterfaceArray, layer):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        xCellPosition = layer.getXP()
        yCellPosition = layer.getYP() + layer.getHeight()
        return geographicMapInterfaceArray[0].getCellPositionAtXYNoThrow(xCellPosition, yCellPosition)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", layer="AllBinaryLayer")
    def getRightPosition(self, geographicMapInterfaceArray, layer):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        xCellPosition = layer.getXP() + layer.getWidth()
        yCellPosition = layer.getYP() + layer.getHeight()
        return geographicMapInterfaceArray[0].getCellPositionAtXYNoThrow(xCellPosition, yCellPosition)
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer", x="int", y="int")
    def getGeographicMapCellPositionIfNotSolidBlockOrOffMapLocation(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer, x, y):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        geographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        topLeftGeographicMapCellPosition = self.getPositionTopLeft(geographicMapInterfaceArray, layer, x, y)
        geographicMapCellPosition = self.getGeographicMapCellPositionIfNotSolidBlockOrOffMap(geographicMapInterfaceArray, geographicMapCellTypeArray, topLeftGeographicMapCellPosition, velocityProperties, layer)
        if geographicMapCellPosition is SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        topRightGeographicMapCellPosition = self.getPositionTopRight(geographicMapInterfaceArray, layer, x, y)
        geographicMapCellPosition = self.getGeographicMapCellPositionIfNotSolidBlockOrOffMap(geographicMapInterfaceArray, geographicMapCellTypeArray, topRightGeographicMapCellPosition, velocityProperties, layer)
        if geographicMapCellPosition is SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        bottomLeftGeographicMapCellPosition = self.getPositionBottomLeft(geographicMapInterfaceArray, layer, x, y)
        geographicMapCellPosition = self.getGeographicMapCellPositionIfNotSolidBlockOrOffMap(geographicMapInterfaceArray, geographicMapCellTypeArray, bottomLeftGeographicMapCellPosition, velocityProperties, layer)
        if geographicMapCellPosition is SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        bottomRightGeographicMapCellPosition = self.getPositionBottomRight(geographicMapInterfaceArray, layer, x, y)
        geographicMapCellPosition = self.getGeographicMapCellPositionIfNotSolidBlockOrOffMap(geographicMapInterfaceArray, geographicMapCellTypeArray, bottomRightGeographicMapCellPosition, velocityProperties, layer)
        if geographicMapCellPosition is SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            pass
        else:
            pass
        return geographicMapCellPosition
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition", velocityProperties="VelocityProperties", layer="AllBinaryLayer")
    def getGeographicMapCellPositionIfNotSolidBlockOrOffMap(self, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition, velocityProperties, layer):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        if geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            possibleStepGeographicMapCellPosition = geographicMapCellPosition
            tiledLayer = geographicMapInterfaceArray[0].getAllBinaryTiledLayer()
            if possibleStepGeographicMapCellPosition.getColumn() > 0 and possibleStepGeographicMapCellPosition.getRow() > 0 and possibleStepGeographicMapCellPosition.getColumn() < tiledLayer.getColumns() and possibleStepGeographicMapCellPosition.getRow() < tiledLayer.getRows():
                self.geographicMapBehavior.getCellTypeAt(geographicMapInterfaceArray, geographicMapCellTypeArray, possibleStepGeographicMapCellPosition)
                hasSolidBlock = self.hasSolidBlock(geographicMapInterfaceArray, geographicMapCellTypeArray)
                hasOffMap = self.isOffMap(geographicMapInterfaceArray, geographicMapCellTypeArray)
                if hasSolidBlock or hasOffMap:
                    self.previousGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                else:
                    self.previousGeographicMapCellPosition = possibleStepGeographicMapCellPosition
                    return possibleStepGeographicMapCellPosition
        else:
            pass
        self.previousGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", geographicMapCellPosition="GeographicMapCellPosition", velocityProperties="VelocityProperties", layer="AllBinaryLayer", x="int", y="int")
    def moveAndLand(self, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition, velocityProperties, layer, x, y):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        if geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            topViewCharacterInterface = (layer)
            topViewCharacterInterface.terrainMove(geographicMapInterfaceArray, geographicMapCellTypeArray, x, y)
        else:
            pass
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer", x="int", y="int")
    def move(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer, x, y):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        geographicMapCellPosition = self.getGeographicMapCellPositionIfNotSolidBlockOrOffMapLocation(geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer, x, y)
        self.moveAndLand(geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition, velocityProperties, layer, x, y)
        if geographicMapCellPosition is SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            return False
        else:
            return True
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer")
    def left(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        geographicMapCellPosition = self.getLeftPosition(geographicMapInterfaceArray, layer)
        if geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            possibleStepGeographicMapCellPosition = geographicMapInterfaceArray[0].getGeographicMapCellPositionFactory().getAt(geographicMapCellPosition.getColumn(), geographicMapCellPosition.getRow() - 1)
            self.geographicMapBehavior.getCellTypeAt(geographicMapInterfaceArray, geographicMapCellTypeArray, possibleStepGeographicMapCellPosition)
            hasSolidBlock = self.hasSolidBlock(geographicMapInterfaceArray, geographicMapCellTypeArray)
            if hasSolidBlock:
                if self.autoStepBlocks:
                    topViewCharacterInterface = (layer)
                    topViewCharacterInterface.leftp()
                else:
                    velocityProperties.getVelocityXBasicDecimalP().setint(0)
            else:
                topViewCharacterInterface = (layer)
                topViewCharacterInterface.leftp()
    

    # throws Exception
    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", geographicMapCellTypeArray="list[GeographicMapCellType]", velocityProperties="VelocityProperties", layer="AllBinaryLayer")
    def right(self, geographicMapInterfaceArray, geographicMapCellTypeArray, velocityProperties, layer):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        geographicMapCellPosition = self.getRightPosition(geographicMapInterfaceArray, layer)
        if geographicMapCellPosition is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            possibleStepGeographicMapCellPosition = geographicMapInterfaceArray[0].getGeographicMapCellPositionFactory().getAt(geographicMapCellPosition.getColumn(), geographicMapCellPosition.getRow() - 1)
            self.geographicMapBehavior.getCellTypeAt(geographicMapInterfaceArray, geographicMapCellTypeArray, possibleStepGeographicMapCellPosition)
            hasSolidBlock = self.hasSolidBlock(geographicMapInterfaceArray, geographicMapCellTypeArray)
            if hasSolidBlock:
                if self.autoStepBlocks:
                    topViewCharacterInterface = (layer)
                    topViewCharacterInterface.rightp()
                else:
                    velocityProperties.getVelocityXBasicDecimalP().setint(0)
            else:
                topViewCharacterInterface = (layer)
                topViewCharacterInterface.rightp()
# from org.allbinary.media.graphics.geography.map.MultiGeographicMapBehavior import MultiGeographicMapBehavior
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.game.physics.acceleration.GravityUtil import GravityUtil
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory


