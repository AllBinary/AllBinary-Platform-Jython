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
# package org.allbinary.business.advertisement.area

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.business.advertisement.area.AdvertisementAreaConstraintsInterface import AdvertisementAreaConstraintsInterface


class AdvertisementAreaConstraints(AdvertisementAreaConstraintsInterface):

    def _init_fields(self):
        if "displayInBrowserContraintsInterface" not in vars(self): self.displayInBrowserContraintsInterface = None
        if "twoDimensionConstraintsInterface" not in vars(self): self.twoDimensionConstraintsInterface = None
    

    @java_hints(document="Document")
    def __init__(self, document):
        from ab.org.allbinary.business.advertisement.area.AdvertisementAreaData import AdvertisementAreaData
        from ab.org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
        from ab.org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraints import DisplayInBrowserContraints
        from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraint import TwoDimensionalConstraint
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        AdvertisementAreaConstraints._init_fields(self)
        node = DomSearchHelper.getNode(AdvertisementAreaData.getInstance().NAME, document.getChildNodes())
        self.displayInBrowserContraintsInterface = DisplayInBrowserContraints(node)
        self.twoDimensionConstraintsInterface = TwoDimensionalConstraint(node)
    

    @java_hints(displayInBrowserContraintsInterface="DisplayInBrowserContraintsInterface")
    def setDisplayInBrowserContraints(self, displayInBrowserContraintsInterface):
        from ab.org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface
        self.displayInBrowserContraintsInterface = displayInBrowserContraintsInterface
    

    @java_hints(twoDimensionConstraintsInterface="TwoDimensionalConstraintInterface")
    def getTwoDimensionContraints_j1(self, twoDimensionConstraintsInterface):
        from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface
        self.twoDimensionConstraintsInterface = twoDimensionConstraintsInterface
    

    def getDisplayInBrowserContraints(self):
        from ab.org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface
        return self.displayInBrowserContraintsInterface
    

    def getTwoDimensionContraints_j0(self):
        from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface
        return self.twoDimensionConstraintsInterface

    def getTwoDimensionContraints(self, *args):
        implementation = AdvertisementAreaConstraints.__dict__.get("getTwoDimensionContraints_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AdvertisementAreaConstraints)(*args)
        return super(AdvertisementAreaConstraints, self).getTwoDimensionContraints(*args)
# from org.allbinary.data.tree.dom.DomSearchHelper import DomSearchHelper
# from org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraints import DisplayInBrowserContraints
# from org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface
# from org.allbinary.logic.control.contraints.size.TwoDimensionalConstraint import TwoDimensionalConstraint
# from org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


