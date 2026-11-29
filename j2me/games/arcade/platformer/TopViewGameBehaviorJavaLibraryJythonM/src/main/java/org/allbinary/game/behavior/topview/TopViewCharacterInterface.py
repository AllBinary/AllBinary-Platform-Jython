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



# Java interface
class TopViewCharacterInterface(object):
    

    def terrainMove(self, geographicMapInterfaceArray, geographicMapCellTypeArray, x, y):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        raise NotImplementedError()
    

    # throws Exception
    def terrainEvent(self, x, y, geographicMapInterfaceArray, geographicMapCellTypeArray, geographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        raise NotImplementedError()
    

    def move(self):
        raise NotImplementedError()
    

    def upp(self):
        raise NotImplementedError()
    

    def leftp(self):
        raise NotImplementedError()
    

    def rightp(self):
        raise NotImplementedError()
    

    # throws Exception
    def reset(self):
        raise NotImplementedError()
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


