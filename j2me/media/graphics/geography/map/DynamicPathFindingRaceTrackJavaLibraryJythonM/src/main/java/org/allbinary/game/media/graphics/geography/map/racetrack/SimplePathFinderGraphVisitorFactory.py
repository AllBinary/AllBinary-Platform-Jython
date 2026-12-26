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
# package org.allbinary.game.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.pathfinding.PathFinderGraphVisitorFactoryBase import PathFinderGraphVisitorFactoryBase


@java_inherited_overloads
class SimplePathFinderGraphVisitorFactory(PathFinderGraphVisitorFactoryBase):
    def _java_defaults(self):
        vars(self).setdefault("edgeMinimum", 0)
        vars(self).setdefault("minPathWeight", 0)
        vars(self).setdefault("maxPathWeight", 0)

    def _init_fields(self):
        if "edgeMinimum" not in vars(self): self.edgeMinimum = 0
        if "minPathWeight" not in vars(self): self.minPathWeight = 0
        if "maxPathWeight" not in vars(self): self.maxPathWeight = 0
    

    @java_hints(edgeMinimum="int", minPathWeight="int", maxPathWeight="int")
    def __init__(self, edgeMinimum, minPathWeight, maxPathWeight):
        SimplePathFinderGraphVisitorFactory._java_defaults(self)
        super(SimplePathFinderGraphVisitorFactory, self).__init__()
        SimplePathFinderGraphVisitorFactory._init_fields(self)
        self.edgeMinimum = edgeMinimum
        self.minPathWeight = minPathWeight
        self.maxPathWeight = maxPathWeight
    

    @java_hints(geographicMapInterface="BasicGeographicMap")
    def getInstance(self, geographicMapInterface):
        from ab.org.allbinary.game.media.graphics.geography.map.racetrack.BasePathFinderGraphVisitor import BasePathFinderGraphVisitor
        from ab.org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
        from ab.org.allbinary.media.graphics.geography.pathfinding.PathFinderGraphVisitorBase import PathFinderGraphVisitorBase
        return BasePathFinderGraphVisitor(geographicMapInterface, self.edgeMinimum, self.minPathWeight, self.maxPathWeight)
# from org.allbinary.media.graphics.geography.map.BasicGeographicMap import BasicGeographicMap
# from org.allbinary.media.graphics.geography.pathfinding.PathFinderGraphVisitorBase import PathFinderGraphVisitorBase


