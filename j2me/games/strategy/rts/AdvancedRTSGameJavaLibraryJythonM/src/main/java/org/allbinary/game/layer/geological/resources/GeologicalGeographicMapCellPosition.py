# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer.geological.resources

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellPosition import GeographicMapCellPosition


@java_inherited_overloads
class GeologicalGeographicMapCellPosition(GeographicMapCellPosition):
    def _java_defaults(self):
        vars(self).setdefault("geologicalResource", None)

    def _init_fields(self):
        if "geologicalResource" not in vars(self): self.geologicalResource = None
    

    @java_hints(column="int", row="int", columns="int", rows="int", width="int", height="int", geologicalResource="GeologicalResource")
    def __init__(self, column, row, columns, rows, width, height, geologicalResource):
        GeologicalGeographicMapCellPosition._java_defaults(self)
        super(GeologicalGeographicMapCellPosition, self).__init__(column, row, columns, rows, width, height)
        GeologicalGeographicMapCellPosition._init_fields(self)
        self.geologicalResource = geologicalResource
    

    def getGeologicalResource(self):
        return self.geologicalResource


