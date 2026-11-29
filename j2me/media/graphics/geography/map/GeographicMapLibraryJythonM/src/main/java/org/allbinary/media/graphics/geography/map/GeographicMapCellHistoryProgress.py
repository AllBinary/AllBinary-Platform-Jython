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
# package org.allbinary.media.graphics.geography.map

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistoryProgressBase import GeographicMapCellHistoryProgressBase


@java_inherited_overloads
class GeographicMapCellHistoryProgress(GeographicMapCellHistoryProgressBase):
    def _java_defaults(self):
        vars(self).setdefault("totalVisitedArray", None)
        vars(self).setdefault("geographicMapCellHistoryArray", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.totalVisitedArray = NullUtil.getInstance().NULL_INT_ARRAY
        self.geographicMapCellHistoryArray = GeographicMapCellHistory.NULL_GEOGRPAHIC_MAP_HISTORY_ARRAY
    

    def __init__(self, geographicMapCellHistoryArray):
        GeographicMapCellHistoryProgress._java_defaults(self)
        super(GeographicMapCellHistoryProgress, self).__init__()
        GeographicMapCellHistoryProgress._init_fields(self)
        self.geographicMapCellHistoryArray = geographicMapCellHistoryArray
        self.init()
    

    def init(self):
        self.totalVisitedArray = [0] * (len(self.geographicMapCellHistoryArray))
    

    def isAnyProgress(self):
        isProgressing = False
        size = len(self.geographicMapCellHistoryArray)
        currentTotalVisited = 0
        totalVisited = 0
        for index in range(0, size):
            totalVisited = self.geographicMapCellHistoryArray[index].getTotalVisited()
            currentTotalVisited = self.totalVisitedArray[index]
            if currentTotalVisited < totalVisited:
                isProgressing = True
                self.totalVisitedArray[index] = totalVisited
        return isProgressing
# from org.allbinary.logic.NullUtil import NullUtil
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellHistory import GeographicMapCellHistory


