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
# package org.allbinary.logic.communication.smtp.configuration.server

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


class EmailServerConfigurationMapping(TableMappingInterface):

    def _init_fields(self):
        if "emailServerConfigurationInterface" not in vars(self): self.emailServerConfigurationInterface = None
    

    @java_hints(emailServerConfigurationInterface="EmailServerConfigurationInterface")
    def __init__(self, emailServerConfigurationInterface):
        EmailServerConfigurationMapping._init_fields(self)
        self.emailServerConfigurationInterface = emailServerConfigurationInterface
    

    def toHashMap(self):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.StdUtil import StdUtil
        hashMap = StdUtil.getInstance().createHashMap()
        hashMap.put(EmailServerConfigurationData.SERVER, self.emailServerConfigurationInterface.getSmtpServer())
        hashMap.put(EmailServerConfigurationData.ACCOUNT, self.emailServerConfigurationInterface.getAccountName())
        hashMap.put(EmailServerConfigurationData.PASSWORD, self.emailServerConfigurationInterface.getPassword())
        return hashMap
    

    # throws Exception
    def getKey(self):
        from ab.org.allbinary.logic.communication.smtp.configuration.server.EmailServerConfigurationData import EmailServerConfigurationData
        return EmailServerConfigurationData.NAME
    

    # throws Exception
    def toVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        vector = BasicArrayListD()
        vector.add(self.emailServerConfigurationInterface.getSmtpServer())
        return vector
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil


