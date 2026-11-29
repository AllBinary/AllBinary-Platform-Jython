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
# package org.allbinary.media.graphics.geography.map

from __future__ import absolute_import, division, print_function, unicode_literals



class MultiGeographicMapBehavior(object):
    

    # throws Exception
    def getCellTypeAt(self, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        size = len(geographicMapInterfaceArray)
        cellType = GeographicMapCellType.NULL_GEOGRAPHIC_MAP_CELL_TYPE
        index = size
        while True:
            index = index - 1
            if not (index >= 0): break
            cellType = geographicMapInterfaceArray[index].getCellTypeAt(geographicMapCellPosition)
            geographicMapCellTypeArray[index] = cellType
        return geographicMapCellTypeArray


