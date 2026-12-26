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
# package org.allbinary.media.graphics.geography.pathfinding

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.media.graphics.geography.pathfinding.PathGeneratorInterface import PathGeneratorInterface


class StaticPathGenerator(PathGeneratorInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.logUtil = LogUtil.getInstance()
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
    

    def __init__(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        StaticPathGenerator._init_fields(self)
        PreLogUtil.put("Using Static Path Finding", self, CommonStrings.getInstance().CONSTRUCTOR)
    

    # throws Exception
    @java_hints(geographicMapInterface="object", totalPaths="int")
    def init(self, geographicMapInterface, totalPaths):
        pass
    

    # throws Exception
    @java_hints(geographicMapCellPositionFactory="BasicGeographicMapCellPositionFactory", pathList="BasicArrayList")
    def getGeographicMapCellPositionListFromBasicGeographicMapCellPositionList(self, geographicMapCellPositionFactory, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        list_ = BasicArrayListD()
        size = pathList.size()
        basicGeographicMapCellPosition = None
        geographicMapCellPosition = None
        for index in range(0, size):
            basicGeographicMapCellPosition = pathList.get(index)
            geographicMapCellPosition = geographicMapCellPositionFactory.getAt(basicGeographicMapCellPosition.getColumn(), basicGeographicMapCellPosition.getRow())
            list_.add(geographicMapCellPosition)
        return list_
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", geographicMapCellHistory="GeographicMapCellHistory", pathFindingInfo="PathFindingInfo", totalPaths="int")
    def createList(self, geographicMapInterface, geographicMapCellHistory, pathFindingInfo, totalPaths):
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathCacheFactory import PathCacheFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
        from ab.org.allbinary.media.graphics.geography.map.PathData import PathData
        commonStrings = CommonStrings.getInstance()
        try:
            pathCacheFactory = PathCacheFactory.getInstance()
            mapIdInteger = geographicMapInterface.getAllBinaryTiledLayer().getDataId()
            list_ = pathCacheFactory.getOrCreate(mapIdInteger)
            if list_ is self.basicArrayListUtil.getImmutableInstance():
                list_ = BasicArrayListD()
                smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
                geographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
                id = (_jw if [_jw for _jw in (PathData.getInstance().OFFSET + int(mapIdInteger),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                basicList = pathCacheFactory.getOrCreate(smallIntegerSingletonFactory.getAt(id))
                size = basicList.size()
                pathList = None
                for index in range(0, size):
                    pathList = self.getGeographicMapCellPositionListFromBasicGeographicMapCellPositionList(geographicMapCellPositionFactory, basicList.get(index))
                    list_.add(pathList)
                pathCacheFactory.add(mapIdInteger, list_)
                pathCacheFactory.remove(smallIntegerSingletonFactory.getAt(id))
            self.logUtil.putF(unicode(StringMaker().append("Using Cached Path(s): ").append(StringUtil.getInstance().toString(list_))), self, commonStrings.GET_INSTANCE)
            return list_
        except Exception as e:
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            return BasicArrayListD()
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.BasicGeographicMapCellPositionFactory import BasicGeographicMapCellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.PathData import PathData
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


