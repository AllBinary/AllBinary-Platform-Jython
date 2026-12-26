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
# package org.allbinary.media.graphics.geography.map.platform

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class BasicPlatormGeographicMapCellType(object):

    def _init_fields(self):
        if "types" not in vars(self): self.types = None
    

    @staticmethod
    @java_hints(type_="int")
    def createType(type_):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        types = BasicArrayListS(1)
        types.add(SmallIntegerSingletonFactory.getInstance().getAt(type_))
        basicPlatormGeographicMapCellType = BasicPlatormGeographicMapCellType(types)
        return basicPlatormGeographicMapCellType
    

    @java_hints(types="BasicArrayList")
    def __init__(self, types):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        BasicPlatormGeographicMapCellType._init_fields(self)
        size = types.size()
        typeArray = [0] * (size)
        typeAsInteger = None
        type_ = 0
        for index in range(0, size):
            typeAsInteger = (types.get(index))
            type_ = int(typeAsInteger)
            GeographicMapCellType(type_, 0)
            typeArray[index] = type_
        self.types = typeArray
    

    @java_hints(type_="GeographicMapCellType")
    def isType(self, type_):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        return self.hasType(type_.getType())
    

    @java_hints(type_="int")
    def hasType(self, type_):
        size = len(self.types)
        for index in range(0, size):
            if self.types[index] == type_:
                return True
        return False
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListS import BasicArrayListS


