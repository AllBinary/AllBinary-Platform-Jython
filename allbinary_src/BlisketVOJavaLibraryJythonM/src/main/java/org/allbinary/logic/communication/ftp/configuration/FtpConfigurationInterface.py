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
# package org.allbinary.logic.communication.ftp.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class FtpConfigurationInterface(object):
    

    def getServer(self):
        raise NotImplementedError()
    

    def getPath(self):
        raise NotImplementedError()
    

    def getUserName(self):
        raise NotImplementedError()
    

    def getPassword(self):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setServer(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPath(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setUserName(self, value):
        raise NotImplementedError()
    

    @java_hints(value="str")
    def setPassword(self, value):
        raise NotImplementedError()


