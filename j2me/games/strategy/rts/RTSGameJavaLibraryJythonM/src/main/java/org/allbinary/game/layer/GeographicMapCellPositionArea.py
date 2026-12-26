# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.GeographicMapCellPositionAreaBase import GeographicMapCellPositionAreaBase


@java_inherited_overloads
class GeographicMapCellPositionArea(GeographicMapCellPositionAreaBase):
    def _java_defaults(self):
        vars(self).setdefault("cellPositionsUtil", None)
        vars(self).setdefault("layerCoveringCellPositionsUtil", None)
        vars(self).setdefault("reusableOccupyingGeographicMapCellPositionList", None)
        vars(self).setdefault("reusableSurroundingGeographicMapCellPositionList", None)
        vars(self).setdefault("surroundingCircularIndexUtil", None)
        vars(self).setdefault("layerInterface", None)
        vars(self).setdefault("LIST", None)
        vars(self).setdefault("occupyingGeographicMapCellPositionList", None)
        vars(self).setdefault("surroundingGeographicMapCellPositionList", None)

    def _init_fields(self):
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        from ab.org.allbinary.game.layer.geographic.map.LayerCoveringCellPositionsUtil import LayerCoveringCellPositionsUtil
        from ab.org.allbinary.media.graphics.geography.map.CellPositionsUtil import CellPositionsUtil
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.cellPositionsUtil = CellPositionsUtil.getInstance()
        self.layerCoveringCellPositionsUtil = LayerCoveringCellPositionsUtil.getInstance()
        self.reusableOccupyingGeographicMapCellPositionList = BasicArrayListS(4)
        self.reusableSurroundingGeographicMapCellPositionList = BasicArrayListS(12)
        self.surroundingCircularIndexUtil = CircularIndexUtil.createInstance(0)
        if "layerInterface" not in vars(self): self.layerInterface = None
        self.LIST = BasicArrayListUtil.getInstance().getImmutableInstance()
        self.occupyingGeographicMapCellPositionList = self.LIST
        self.surroundingGeographicMapCellPositionList = self.LIST
    

    @java_hints(layerInterface="AllBinaryLayer")
    def __init__(self, layerInterface):
        GeographicMapCellPositionArea._java_defaults(self)
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(GeographicMapCellPositionArea, self).__init__()
        GeographicMapCellPositionArea._init_fields(self)
        self.layerInterface = layerInterface
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap")
    def update(self, geographicMapInterface):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        self.occupyingGeographicMapCellPositionList = self.layerCoveringCellPositionsUtil.getAllXY(geographicMapInterface, self.layerInterface, self.layerInterface.getXP(), self.layerInterface.getYP(), self.reusableOccupyingGeographicMapCellPositionList)
        self.surroundingGeographicMapCellPositionList = self.cellPositionsUtil.getAllSurrounding(geographicMapInterface, self.occupyingGeographicMapCellPositionList, self.reusableSurroundingGeographicMapCellPositionList)
        self.surroundingCircularIndexUtil.setSize(self.surroundingGeographicMapCellPositionList.size())
    

    def getOccupyingGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.occupyingGeographicMapCellPositionList
    

    def getSurroundingGeographicMapCellPositionList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.surroundingGeographicMapCellPositionList
    

    def getNextSurroundingGeographicMapCellPosition(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        geographicMapCellPosition = self.surroundingGeographicMapCellPositionList.get(self.surroundingCircularIndexUtil.getIndex())
        self.surroundingCircularIndexUtil.next()
        return geographicMapCellPosition
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
# from org.allbinary.game.layer.geographic.map.LayerCoveringCellPositionsUtil import LayerCoveringCellPositionsUtil
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.CellPositionsUtil import CellPositionsUtil
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.util.BasicArrayListS import BasicArrayListS
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


