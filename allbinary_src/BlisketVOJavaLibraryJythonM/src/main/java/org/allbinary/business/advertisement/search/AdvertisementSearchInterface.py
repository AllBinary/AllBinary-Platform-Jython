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
# package org.allbinary.business.advertisement.search

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class AdvertisementSearchInterface(object):
    

    def getWebSite(self):
        from ab.org.allbinary.business.advertisement.search.website.AdvertisementWebsiteInterface import AdvertisementWebsiteInterface
        raise NotImplementedError()
    

    def getCategory(self):
        from ab.org.allbinary.business.advertisement.search.category.AdvertisementCategoryInterface import AdvertisementCategoryInterface
        raise NotImplementedError()
    

    def getSizeConstraints(self):
        from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface
        raise NotImplementedError()
    

    def getPricingConstraints(self):
        from ab.org.allbinary.logic.control.contraints.price.PriceConstraintInterface import PriceConstraintInterface
        raise NotImplementedError()
    

    def getPageNumber(self):
        raise NotImplementedError()
    

    def getProductsPerPage(self):
        raise NotImplementedError()
    

    def getSearchParams(self):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
    

    @java_hints(advertisementCategoryInterface="AdvertisementCategoryInterface")
    def setCategory(self, advertisementCategoryInterface):
        from ab.org.allbinary.business.advertisement.search.category.AdvertisementCategoryInterface import AdvertisementCategoryInterface
        raise NotImplementedError()
    

    @java_hints(twoDimensionConstraintsInterface="TwoDimensionalConstraintInterface")
    def setSizeConstraints(self, twoDimensionConstraintsInterface):
        from ab.org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface
        raise NotImplementedError()
    

    @java_hints(priceConstraintInterface="PriceConstraintInterface")
    def setPricingConstraints(self, priceConstraintInterface):
        from ab.org.allbinary.logic.control.contraints.price.PriceConstraintInterface import PriceConstraintInterface
        raise NotImplementedError()
    

    @java_hints(pageNumber="int")
    def setPageNumber(self, pageNumber):
        raise NotImplementedError()
    

    @java_hints(productsPerPage="int")
    def setProductsPerPage(self, productsPerPage):
        raise NotImplementedError()
    

    @java_hints(columnAndKeywordHashMap="HashMap")
    def setSearchParams(self, columnAndKeywordHashMap):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.business.advertisement.search.category.AdvertisementCategoryInterface import AdvertisementCategoryInterface
# from org.allbinary.business.advertisement.search.website.AdvertisementWebsiteInterface import AdvertisementWebsiteInterface
# from org.allbinary.logic.control.contraints.price.PriceConstraintInterface import PriceConstraintInterface
# from org.allbinary.logic.control.contraints.size.TwoDimensionalConstraintInterface import TwoDimensionalConstraintInterface


