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

from ab.org.allbinary.business.init.db.DatabaseConnectionInfoInterface import DatabaseConnectionInfoInterface


class DbConnectionInfo(DatabaseConnectionInfoInterface):

    def _init_fields(self):
        if "jdbcDriver" not in vars(self): self.jdbcDriver = None
        if "name" not in vars(self): self.name = None
        if "userName" not in vars(self): self.userName = None
        if "password" not in vars(self): self.password = None
        if "schema" not in vars(self): self.schema = None
        if "server" not in vars(self): self.server = None
        if "port" not in vars(self): self.port = None
        if "url" not in vars(self): self.url = None
        if "host" not in vars(self): self.host = None
        self.SCHEMA_SEP = "://"
        self.USER_NAME_KEY = "?user="
        self.PASSWORD_KEY = "&password="
    

    def __init__(self):
        DbConnectionInfo._init_fields(self)
    

    def updateUrl(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.updateHost()
        stringBuffer = StringMaker()
        stringBuffer.append(self.getHost())
        stringBuffer.append(self.getName())
        stringBuffer.append(self.getUserNameKey())
        stringBuffer.append(self.getUserName())
        stringBuffer.append(self.getPasswordKey())
        stringBuffer.append(self.getPassword())
        self.url = unicode(stringBuffer)
    

    def getUrl(self):
        return self.url
    

    def getJdbcDriver(self):
        return self.jdbcDriver
    

    def getName(self):
        return self.name
    

    def getUserName(self):
        return self.userName
    

    def getPassword(self):
        return self.password
    

    def updateHost(self):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(self.getSchema())
        stringBuffer.append(self.SCHEMA_SEP)
        stringBuffer.append(self.getServer())
        if self.getPort() is not None and __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_length"]).java_length(self.getPort()) > 1:
            stringBuffer.append(CommonSeps.getInstance().COLON)
            stringBuffer.append(self.getPort())
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        self.host = unicode(stringBuffer)
    

    def getHost(self):
        return self.host
    

    def getSchema(self):
        return self.schema
    

    def getServer(self):
        return self.server
    

    def getPort(self):
        return self.port
    

    def setJdbcDriver(self, value):
        self.jdbcDriver = value
    

    def setName(self, value):
        self.name = value
        self.updateUrl()
    

    def setUserName(self, value):
        self.userName = value
        self.updateUrl()
    

    def setPassword(self, value):
        self.password = value
        self.updateUrl()
    

    def setSchema(self, value):
        self.schema = value
        self.updateUrl()
    

    def setServer(self, value):
        self.server = value
        self.updateUrl()
    

    def setPort(self, value):
        self.port = value
        self.updateUrl()
    

    def getUserNameKey(self):
        return self.USER_NAME_KEY
    

    def getPasswordKey(self):
        return self.PASSWORD_KEY
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


