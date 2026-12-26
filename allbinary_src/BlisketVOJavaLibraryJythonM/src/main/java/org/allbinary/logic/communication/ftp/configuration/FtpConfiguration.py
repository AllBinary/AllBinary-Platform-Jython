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
from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationInterface import FtpConfigurationInterface


class FtpConfiguration(FtpConfigurationInterface):

    def _init_fields(self):
        if "ftpServer" not in vars(self): self.ftpServer = None
        if "ftpPath" not in vars(self): self.ftpPath = None
        if "ftpUserName" not in vars(self): self.ftpUserName = None
        if "ftpPassword" not in vars(self): self.ftpPassword = None

    def __init__(self, *args):
        if len(args) == 0:
            FtpConfiguration._constructor0(self, *args)
        elif len(args) == 1:
            FtpConfiguration._constructor1(self, *args)
    

    def _constructor0(self):
        FtpConfiguration._init_fields(self)
    

    @java_hints(hashMap="HashMap")
    def _constructor1(self, hashMap):
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.org.allbinary.logic.communication.ftp.configuration.FtpConfigurationData import FtpConfigurationData
        from ab.java.util.HashMap import HashMap
        FtpConfiguration._init_fields(self)
        self.ftpServer = hashMap.get(FtpConfigurationData.SERVER)
        self.ftpPath = hashMap.get(FtpConfigurationData.PATH)
        self.ftpUserName = hashMap.get(FtpConfigurationData.USERNAME)
        self.ftpPassword = hashMap.get(FtpConfigurationData.PASSWORD)
    

    def getServer(self):
        return self.ftpServer
    

    def getPath(self):
        return self.ftpPath
    

    def getUserName(self):
        return self.ftpUserName
    

    def getPassword(self):
        return self.ftpPassword
    

    @java_hints(value="str")
    def setServer(self, value):
        self.ftpServer = value
    

    @java_hints(value="str")
    def setPath(self, value):
        self.ftpPath = value
    

    @java_hints(value="str")
    def setUserName(self, value):
        self.ftpUserName = value
    

    @java_hints(value="str")
    def setPassword(self, value):
        self.ftpPassword = value
# from java.util.HashMap import HashMap


