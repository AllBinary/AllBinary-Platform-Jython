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
# package org.allbinary.media.graphics.geography.map.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class GeographicMapCellPositionEventUtil(object):

    def _init_fields(self):
        if "geographicMapCellPositionEvent" not in vars(self): self.geographicMapCellPositionEvent = None
        self.geographicMapCellPositionEventHandler = GeographicMapCellPositionEventHandler.getInstance()
    

    @java_hints(anyType="object")
    def __init__(self, anyType):
        from ab.org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEvent import GeographicMapCellPositionEvent
        from ab.org.allbinary.graphics.CellPositionFactory import CellPositionFactory
        GeographicMapCellPositionEventUtil._init_fields(self)
        self.geographicMapCellPositionEvent = GeographicMapCellPositionEvent(anyType, CellPositionFactory.getInstance().NONE)
    

    # throws Exception
    @java_hints(geographicMapCellPositionTracking="GeographicMapCellPositionTracking")
    def update(self, geographicMapCellPositionTracking):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionTracking import GeographicMapCellPositionTracking
        self.geographicMapCellPositionEvent.setGeographicMapCellPosition(geographicMapCellPositionTracking.getCurrentGeographicMapCellPosition())
        self.geographicMapCellPositionEventHandler.fireEvent(self.geographicMapCellPositionEvent)
    

    # throws Exception
    @java_hints(geographicMapCellPositionTracking="GeographicMapCellPositionTracking")
    def remove(self, geographicMapCellPositionTracking):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPositionTracking import GeographicMapCellPositionTracking
        self.geographicMapCellPositionEvent.setGeographicMapCellPosition(geographicMapCellPositionTracking.getCurrentGeographicMapCellPosition())
        self.geographicMapCellPositionEventHandler.fireRemoveEvent(self.geographicMapCellPositionEvent)
# from org.allbinary.graphics.CellPositionFactory import CellPositionFactory
# from org.allbinary.media.graphics.geography.map.GeographicMapCellPositionTracking import GeographicMapCellPositionTracking
from ab.org.allbinary.media.graphics.geography.map.event.GeographicMapCellPositionEventHandler import GeographicMapCellPositionEventHandler


