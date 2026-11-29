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



# Java interface
class AdvertisementsInterface(object):
    

    def add(self, advertisementInterface):
        raise NotImplementedError()
    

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
    

    def setCurrentPageNum(self, currentPageNum):
        raise NotImplementedError()
    

    def setErrorDescription(self, errorDescription):
        raise NotImplementedError()
    

    def setErrorNum(self, errorNum):
        raise NotImplementedError()
    

    def setNumberOfProductsInPage(self, numberOfProductsInPage):
        raise NotImplementedError()
    

    def setStatusCode(self, statusCode):
        raise NotImplementedError()
    

    def setTotalNumberOfProducts(self, totalNumberOfProducts):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()


