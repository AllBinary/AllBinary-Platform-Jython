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
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.system.security.licensing.AbeLicenseInterface import AbeLicenseInterface


class AbeClientLicense(AbeLicenseInterface):

    def _init_fields(self):
        if "hashtable" not in vars(self): self.hashtable = None
        if "id" not in vars(self): self.id = None
        if "servers" not in vars(self): self.servers = None
        if "special" not in vars(self): self.special = None
        if "licenseType" not in vars(self): self.licenseType = None
    

    @java_hints(hashtable="ABHashtable[object, object]")
    def __init__(self, hashtable):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationData import AbeClientInformationData
        from ab.org.allbinary.logic.system.security.licensing.LicenseTypeFactory import LicenseTypeFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        AbeClientLicense._init_fields(self)
        self.hashtable = StdUtil.getInstance().createHashtable()
        abeClientInformationData = AbeClientInformationData.getInstance()
        keyValue = hashtable.get(abeClientInformationData.KEY)
        if keyValue is not None:
            if isinstance(keyValue, basestring):
                self.hashtable.put(abeClientInformationData.KEY, keyValue)
        self.id = hashtable.get(abeClientInformationData.LICENSEID)
        vector = hashtable.get(abeClientInformationData.LICENSESERVERS)
        self.servers = BasicArrayListD()
        size = vector.size()
        for index in range(0, size):
            self.servers.add(vector.get(index))
        stringUtil = StringUtil.getInstance()
        self.setSpecial(stringUtil.getNonNull(hashtable.get(abeClientInformationData.SPECIAL)))
        licenseTypeString = stringUtil.getNonNull(hashtable.get(abeClientInformationData.LICENSE_TYPE))
        self.licenseType = LicenseTypeFactory.getInstance().getInstance(licenseTypeString)
    

    @staticmethod
    @java_hints(resultHashtable="ABHashtable[object, object]")
    def hasRequiredKeys(resultHashtable):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationData import AbeClientInformationData
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        abeClientInformationData = AbeClientInformationData.getInstance()
        if resultHashtable.containsKey(abeClientInformationData.LICENSEID) and resultHashtable.containsKey(abeClientInformationData.LICENSESERVERS) and resultHashtable.containsKey(abeClientInformationData.KEY) and resultHashtable.containsKey(abeClientInformationData.LICENSE_TYPE):
            return True
        else:
            return False
    

    def hasKey(self):
        return java_predicate(self, "isValid")
    

    @java_hints(keyName="str")
    def getKey(self, keyName):
        return self.hashtable.get(keyName)
    

    def getLicenseId(self):
        return self.id
    

    def getServers(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.servers
    

    def isValid(self):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationData import AbeClientInformationData
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        if not (stringValidationUtil.isEmpty(self.getKey(AbeClientInformationData.getInstance().KEY))):
            return True
        return False
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        BREAK = "<br/>"
        stringBuffer.append("License Id: ")
        stringBuffer.append(self.getLicenseId())
        stringBuffer.append(BREAK)
        stringBuffer.append("Is Valid: ")
        stringBuffer.appendboolean(java_predicate(self, "isValid"))
        stringBuffer.append(BREAK)
        stringBuffer.append("Keys: ")
        stringBuffer.append(unicode(self.hashtable))
        stringBuffer.append(BREAK)
        serverVector = self.getServers()
        size = serverVector.size()
        for index in range(0, size):
            nextServerString = serverVector.get(index)
            stringBuffer.append("Server: ")
            stringBuffer.append(nextServerString)
            stringBuffer.append(BREAK)
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    @java_hints(special="str")
    def setSpecial(self, special):
        self.special = special
    

    def getSpecial(self):
        return self.special
    

    def getLicenseType(self):
        return self.licenseType
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


