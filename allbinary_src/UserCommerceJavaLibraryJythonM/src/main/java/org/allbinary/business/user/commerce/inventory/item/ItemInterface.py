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
# package org.allbinary.business.user.commerce.inventory.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


# Java interface
@java_inherited_overloads
class ItemInterface(TableMappingInterface):
    

    @java_hints(itemId="str")
    def setId(self, itemId):
        raise NotImplementedError()
    

    @java_hints(number="str")
    def setNumber(self, number):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setInBaskets(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setWeight(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setEnabled(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setNewOrUsed(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setSummary(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setDistributor(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setIdUsedByDistributor(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setProducedBy(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setProductionDate(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setStartProductionDate(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setDescription(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setKeywords(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setCategory(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setType(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setSmallImage(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setMediumImage(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setLargeImage(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setTimeEntered(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setLastModified(self, value):
        raise NotImplementedError()
    

    @java_hints(value="Money")
    def setPrice(self, value):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setComment(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setCustoms(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setDownloads(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setGroups(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setOptions(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPermissions(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setSpecials(self, value):
        raise NotImplementedError()
    

    def getId(self):
        raise NotImplementedError()
    

    def getNumber(self):
        raise NotImplementedError()
    

    def getInBaskets(self):
        raise NotImplementedError()
    

    def getWeight(self):
        raise NotImplementedError()
    

    def getEnabled(self):
        raise NotImplementedError()
    

    def getNewOrUsed(self):
        raise NotImplementedError()
    

    def getSummary(self):
        raise NotImplementedError()
    

    def getDistributor(self):
        raise NotImplementedError()
    

    def getIdUsedByDistributor(self):
        raise NotImplementedError()
    

    def getProducedBy(self):
        raise NotImplementedError()
    

    def getProductionDate(self):
        raise NotImplementedError()
    

    def getStartProductionDate(self):
        raise NotImplementedError()
    

    def getDescription(self):
        raise NotImplementedError()
    

    def getKeywords(self):
        raise NotImplementedError()
    

    def getCategory(self):
        raise NotImplementedError()
    

    def getType(self):
        raise NotImplementedError()
    

    def getSmallImage(self):
        raise NotImplementedError()
    

    def getMediumImage(self):
        raise NotImplementedError()
    

    def getLargeImage(self):
        raise NotImplementedError()
    

    def getTimeEntered(self):
        raise NotImplementedError()
    

    def getLastModified(self):
        raise NotImplementedError()
    

    def getPrice(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
    

    def getComment(self):
        raise NotImplementedError()
    

    def getCustoms(self):
        raise NotImplementedError()
    

    def getDownloads(self):
        raise NotImplementedError()
    

    def getGroups(self):
        raise NotImplementedError()
    

    def getOptions(self):
        raise NotImplementedError()
    

    def getPermissions(self):
        raise NotImplementedError()
    

    def getSpecials(self):
        raise NotImplementedError()
    

    def getTotal(self):
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        raise NotImplementedError()
# from org.allbinary.business.user.commerce.money.Money import Money


