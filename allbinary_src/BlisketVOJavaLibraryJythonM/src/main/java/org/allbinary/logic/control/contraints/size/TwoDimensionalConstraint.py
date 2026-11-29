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

from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface


class TwoDimensionalConstraint(TwoDimensionalConstraintInterface):

    def _init_fields(self):
        if "widthSizeConstraintInterface" not in vars(self): self.widthSizeConstraintInterface = None
        if "heightSizeConstraintInterface" not in vars(self): self.heightSizeConstraintInterface = None
    

    def __init__(self, node):
        from ab.org.w3c.dom.Node import Node
        TwoDimensionalConstraint._init_fields(self)
    

    def getHeight(self):
        return self.heightSizeConstraintInterface
    

    def getWidth(self):
        return self.widthSizeConstraintInterface
    

    def setHeight(self, heightSizeConstraintInterface):
        self.heightSizeConstraintInterface = heightSizeConstraintInterface
    

    def setWidth(self, widthSizeConstraintInterface):
        self.widthSizeConstraintInterface = widthSizeConstraintInterface
# from org.w3c.dom.Node import Node


