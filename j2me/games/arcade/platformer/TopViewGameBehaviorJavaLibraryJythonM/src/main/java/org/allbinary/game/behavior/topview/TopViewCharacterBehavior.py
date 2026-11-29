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



class TopViewCharacterBehavior(object):
    

    # throws Exception
    def terrainEvent(self, layer, direction, x, y, geographicMapInterfaceArray, geographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        pass
    

    def terrainMove(self, layer, geographicMapInterfaceArray, x, y):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        pass
    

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
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
# from org.allbinary.media.graphics.geography.map.topview.BasicTopViewGeographicMapCellTypeFactory import BasicTopViewGeographicMapCellTypeFactory


