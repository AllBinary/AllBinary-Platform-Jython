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
# package org.allbinary.layer.relationship

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship


@java_inherited_overloads
class RelativeLayerRelationship(RelativeRelationship):
    def _java_defaults(self):
        vars(self).setdefault("layer", None)

    def _init_fields(self):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.layer = AllBinaryLayer.NULL_ALLBINARY_LAYER
    

    @java_hints(layer="AllBinaryLayer", point="GPoint", typesAllowedList="BasicArrayList")
    def __init__(self, layer, point, typesAllowedList):
        RelativeLayerRelationship._java_defaults(self)
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        super(RelativeLayerRelationship, self).__init__(point, typesAllowedList)
        RelativeLayerRelationship._init_fields(self)
        self.layer = layer
    

    def getX(self):
        return self.layer.getXP() + java_super_call(super(RelativeLayerRelationship, self), "getX")
    

    def getY(self):
        return self.layer.getYP() + java_super_call(super(RelativeLayerRelationship, self), "getY")
    

    def getZ(self):
        return self.layer.getZP() + java_super_call(super(RelativeLayerRelationship, self), "getZ")
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.util.BasicArrayList import BasicArrayList


