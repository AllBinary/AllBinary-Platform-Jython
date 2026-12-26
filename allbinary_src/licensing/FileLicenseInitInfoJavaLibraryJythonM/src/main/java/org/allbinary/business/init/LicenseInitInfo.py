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
# package org.allbinary.business.init

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class LicenseInitInfo(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.id = StringUtil.getInstance().EMPTY_STRING
        self.serverVector = BasicArrayListD()
    

    def __init__(self):
        LicenseInitInfo._init_fields(self)
    

    def getLicenseId(self):
        return self.id
    

    @java_hints(index="int")
    def getServer(self, index):
        return self.serverVector.objectArray[index]
    

    def getNumberOfServers(self):
        return self.serverVector.size()
    

    @java_hints(value="str")
    def setLicenseId(self, value):
        self.id = value
    

    def clearServers(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.serverVector = BasicArrayListD()
    

    @java_hints(value="str", index="int")
    def setServer(self, value, index):
        self.serverVector.addAt(index, value)
    

    @java_hints(value="str")
    def addServer(self, value):
        self.serverVector.add(value)
    

    def getServerList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.serverVector
    

    @java_hints(servers="BasicArrayList")
    def setServerList(self, servers):
        from ab.org.allbinary.debug.DebugFactory import DebugFactory
        from ab.org.allbinary.debug.NoDebug import NoDebug
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if DebugFactory.getInstance() is NoDebug.getInstance():
            self.serverVector = servers
# from org.allbinary.debug.DebugFactory import DebugFactory
# from org.allbinary.debug.NoDebug import NoDebug
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


