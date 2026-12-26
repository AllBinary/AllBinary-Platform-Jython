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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class LayerPlacer(object):

    def _init_fields(self):
        from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil
        self.enumerationUtil = EnumerationUtil.getInstance()
        if "layerInterfaceVisitor" not in vars(self): self.layerInterfaceVisitor = None
        if "dimension" not in vars(self): self.dimension = None
    

    @java_hints(layerInterfaceVisitor="LayerInterfaceVisitor", dimension="GPoint")
    def __init__(self, layerInterfaceVisitor, dimension):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.LayerInterfaceVisitor import LayerInterfaceVisitor
        LayerPlacer._init_fields(self)
        self.layerInterfaceVisitor = layerInterfaceVisitor
        self.dimension = dimension
    

    # throws Exception
    @java_hints(list_="BasicArrayList")
    def processList(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = list_.size()
        layerPlacementInterface = None
        for index in range(0, size):
            layerPlacementInterface = list_.objectArray[index]
            self.process(layerPlacementInterface)
    

    # throws Exception
    @java_hints(layerPlacementInterface="LayerPlacementInterface")
    def process(self, layerPlacementInterface):
        from ab.java.util.Enumeration import Enumeration
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.LayerInterfaceFactory import LayerInterfaceFactory
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        relativePoint = self.getPoint(layerPlacementInterface)
        layerInterfaceFactory = LayerInterfaceFactory.getInstance()
        hashtable = layerPlacementInterface.getInstance()
        enumeration = hashtable.keys()
        point = None
        layerHashtable = None
        x = 0
        y = 0
        z = 0
        layerInterface = None
        while self.enumerationUtil.hasMoreElements(enumeration):
            point = self.enumerationUtil.nextElement(enumeration)
            layerHashtable = hashtable.get(point)
            x = point.getX() + relativePoint.getX()
            y = point.getY() + relativePoint.getY()
            z = point.getZ() + relativePoint.getZ()
            layerInterface = layerInterfaceFactory.getNexInstance(layerHashtable, x, y, z)
            self.layerInterfaceVisitor.visit(layerInterface)
    

    # throws Exception
    @java_hints(layerPlacementInterface="LayerPlacementInterface")
    def getPoint(self, layerPlacementInterface):
        from ab.org.allbinary.game.layer.LayerPlacementTypeFactory import LayerPlacementTypeFactory
        from ab.org.allbinary.game.layer.LayerPlacementTypeFactory import LayerPlacementTypeFactory
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        pointFactory = PointFactory.getInstance()
        layerPlacementType = layerPlacementInterface.getLayerType()
        if layerPlacementType is LayerPlacementTypeFactory.getInstance().MAP:
            width = layerPlacementInterface.getWidth()
            height = layerPlacementInterface.getHeight()
            x = (java_divide((self.dimension.getX() - width), 2))
            y = (java_divide((self.dimension.getY() - height), 2))
            return pointFactory.createXY(x, y)
        elif layerPlacementType is LayerPlacementTypeFactory.getInstance().UP:
            width = layerPlacementInterface.getWidth()
            height = layerPlacementInterface.getHeight()
            x = (java_divide((self.dimension.getX() - width), 2))
            y = (_jw if [_jw for _jw in (-height,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            return pointFactory.createXY(x, y)
        else:
            raise Exception("PlacementType Not Recognized")
# from java.util.Enumeration import Enumeration
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.LayerInterfaceFactory import LayerInterfaceFactory
# from org.allbinary.layer.LayerInterfaceVisitor import LayerInterfaceVisitor
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.EnumerationUtil import EnumerationUtil


