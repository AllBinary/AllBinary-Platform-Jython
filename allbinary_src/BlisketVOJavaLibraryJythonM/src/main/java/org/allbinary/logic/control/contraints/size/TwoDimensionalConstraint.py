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
# package org.allbinary.logic.control.contraints.size

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface


class TwoDimensionalConstraint(TwoDimensionalConstraintInterface):

    def _init_fields(self):
        if "widthSizeConstraintInterface" not in vars(self): self.widthSizeConstraintInterface = None
        if "heightSizeConstraintInterface" not in vars(self): self.heightSizeConstraintInterface = None
    

    @java_hints(node="Node")
    def __init__(self, node):
        from ab.org.w3c.dom.Node import Node
        TwoDimensionalConstraint._init_fields(self)
    

    def getHeight(self):
        return self.heightSizeConstraintInterface
    

    def getWidth(self):
        return self.widthSizeConstraintInterface
    

    @java_hints(heightSizeConstraintInterface="SizeConstraintInterface")
    def setHeight(self, heightSizeConstraintInterface):
        self.heightSizeConstraintInterface = heightSizeConstraintInterface
    

    @java_hints(widthSizeConstraintInterface="SizeConstraintInterface")
    def setWidth(self, widthSizeConstraintInterface):
        self.widthSizeConstraintInterface = widthSizeConstraintInterface
# from org.w3c.dom.Node import Node


