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
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.identification.GroupInterfaceCompositeInterface import GroupInterfaceCompositeInterface
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
from ab.org.allbinary.layer.NamedInterface import NamedInterface
from ab.org.allbinary.layer.PositionInterface import PositionInterface


# Java interface
@java_inherited_overloads
class LayerInterface(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(NamedInterface, PaintableInterface, GroupInterfaceCompositeInterface, PositionInterface))
    

    def getHeight(self):
        raise NotImplementedError()
    

    def getWidth(self):
        raise NotImplementedError()
    

    def getHalfHeight(self):
        raise NotImplementedError()
    

    def getHalfWidth(self):
        raise NotImplementedError()
    

    def getXP(self):
        raise NotImplementedError()
    

    def getYP(self):
        raise NotImplementedError()
    

    def getZP(self):
        raise NotImplementedError()
    

    def getX2(self):
        raise NotImplementedError()
    

    def getY2(self):
        raise NotImplementedError()
    

    def getZ2(self):
        raise NotImplementedError()
    

    def isVisible(self):
        raise NotImplementedError()
    

    @java_hints(dx="int", dy="int", dz="int")
    def moveDXYZ(self, dx, dy, dz):
        raise NotImplementedError()
    

    @java_hints(visible="bool")
    def setVisible(self, visible):
        raise NotImplementedError()
    

    def implmentsTickableInterface(self):
        raise NotImplementedError()
    

    def implmentsCollidableInterface(self):
        raise NotImplementedError()
    

    def implmentsGameInputInterface(self):
        raise NotImplementedError()
    

    def implmentsArtificialIntelligenceCompositeInterface(self):
        raise NotImplementedError()
    

    def getType(self):
        raise NotImplementedError()


