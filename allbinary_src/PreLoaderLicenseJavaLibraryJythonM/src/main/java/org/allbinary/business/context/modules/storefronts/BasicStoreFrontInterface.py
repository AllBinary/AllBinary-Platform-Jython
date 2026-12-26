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
# package org.allbinary.business.context.modules.storefronts

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class BasicStoreFrontInterface(object):
    

    def getTestHtmlPath(self):
        raise NotImplementedError()
    

    def getCurrentHostName(self):
        raise NotImplementedError()
    

    def getCurrentHostNamePath(self):
        raise NotImplementedError()
    

    def getCurrentHomeHostName(self):
        raise NotImplementedError()
    

    def getCurrentHomeHostNamePath(self):
        raise NotImplementedError()
    

    def getName(self):
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def getBasketName(self):
        raise NotImplementedError()
    

    def getHomeHostName(self):
        raise NotImplementedError()
    

    def getHomeHostNamePath(self):
        raise NotImplementedError()
    

    def getHostName(self):
        raise NotImplementedError()
    

    def getHostNamePath(self):
        raise NotImplementedError()
    

    def getTestHomeHostName(self):
        raise NotImplementedError()
    

    def getTestHomeHostNamePath(self):
        raise NotImplementedError()
    

    def getTestHostName(self):
        raise NotImplementedError()
    

    def getTestHostNamePath(self):
        raise NotImplementedError()
    

    def getStaticPath(self):
        raise NotImplementedError()
    

    def getCategoryPath(self):
        raise NotImplementedError()
    

    # throws Exception
    def getSubStores(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def getTagLocation(self):
        raise NotImplementedError()
    

    def getPackageLocation(self):
        raise NotImplementedError()
    

    def getInventoryControl(self):
        raise NotImplementedError()
    

    def getFtp(self):
        raise NotImplementedError()
    

    def getFtpPath(self):
        raise NotImplementedError()
    

    def getFtpUserName(self):
        raise NotImplementedError()
    

    def getFtpPassword(self):
        raise NotImplementedError()
    

    def getTestFtp(self):
        raise NotImplementedError()
    

    def getTestFtpPath(self):
        raise NotImplementedError()
    

    def getTestFtpUserName(self):
        raise NotImplementedError()
    

    def getTestFtpPassword(self):
        raise NotImplementedError()
    

    def getTimeCreated(self):
        raise NotImplementedError()
    

    def getLastModified(self):
        raise NotImplementedError()
# from org.allbinary.util.BasicArrayList import BasicArrayList


