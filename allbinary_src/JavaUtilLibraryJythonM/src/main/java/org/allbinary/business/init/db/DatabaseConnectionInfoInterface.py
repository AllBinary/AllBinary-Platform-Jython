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
# package org.allbinary.business.init.db

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class DatabaseConnectionInfoInterface(object):
    

    def getUrl(self):
        raise NotImplementedError()
    

    def getJdbcDriver(self):
        raise NotImplementedError()
    

    def getName(self):
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def getPassword(self):
        raise NotImplementedError()
    

    def getHost(self):
        raise NotImplementedError()
    

    def getSchema(self):
        raise NotImplementedError()
    

    def getServer(self):
        raise NotImplementedError()
    

    def getPort(self):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setJdbcDriver(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setUserName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPassword(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setSchema(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setServer(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPort(self, value):
        raise NotImplementedError()
    

    def getUserNameKey(self):
        raise NotImplementedError()
    

    def getPasswordKey(self):
        raise NotImplementedError()


