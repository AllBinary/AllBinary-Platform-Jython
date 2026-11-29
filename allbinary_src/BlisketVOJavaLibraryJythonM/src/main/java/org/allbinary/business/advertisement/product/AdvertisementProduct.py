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
# package org.allbinary.business.advertisement.product

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.org.allbinary.business.advertisement.product.AdvertisementProductInterface import AdvertisementProductInterface


class AdvertisementProduct(AdvertisementProductInterface):

    def _init_fields(self):
        if "type_" not in vars(self): self.type_ = None
        if "link" not in vars(self): self.link = None
        if "number" not in vars(self): self.number = 0
        if "constraint" not in vars(self): self.constraint = None
    

    def __init__(self):
        AdvertisementProduct._init_fields(self)
    

    def getType(self):
        return self.type_
    

    def getLink(self):
        return self.link
    

    def getNumber(self):
        return self.number
    

    def getTwoDimensionalConstraint(self):
        from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface
        return self.constraint
# from org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface


