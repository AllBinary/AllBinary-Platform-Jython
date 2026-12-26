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
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class AdvertisementsInterface(object):
    

    @java_hints(advertisementInterface="AdvertisementInterface")
    def add(self, advertisementInterface):
        raise NotImplementedError()
    

    @java_hints(index="int")
    def get(self, index):
        raise NotImplementedError()
    

    def getCurrentPageNum(self):
        raise NotImplementedError()
    

    def getErrorDescription(self):
        raise NotImplementedError()
    

    def getErrorNum(self):
        raise NotImplementedError()
    

    def getNumberOfPosters(self):
        raise NotImplementedError()
    

    def getNumberOfProductsInPage(self):
        raise NotImplementedError()
    

    def getStatusCode(self):
        raise NotImplementedError()
    

    def getTotalNumberOfProducts(self):
        raise NotImplementedError()
    

    def isSearchValid(self):
        raise NotImplementedError()
    

    @java_hints(currentPageNum="int")
    def setCurrentPageNum(self, currentPageNum):
        raise NotImplementedError()
    

    @java_hints(errorDescription="str")
    def setErrorDescription(self, errorDescription):
        raise NotImplementedError()
    

    @java_hints(errorNum="str")
    def setErrorNum(self, errorNum):
        raise NotImplementedError()
    

    @java_hints(numberOfProductsInPage="int")
    def setNumberOfProductsInPage(self, numberOfProductsInPage):
        raise NotImplementedError()
    

    @java_hints(statusCode="int")
    def setStatusCode(self, statusCode):
        raise NotImplementedError()
    

    @java_hints(totalNumberOfProducts="int")
    def setTotalNumberOfProducts(self, totalNumberOfProducts):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()


