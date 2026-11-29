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



# Java interface
class AbeClientInformationInterface(object):
    

    def init(self):
        raise NotImplementedError()
    

    def getOperatingSystemInterface(self):
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        raise NotImplementedError()
    

    def getName(self):
        raise NotImplementedError()
    

    def getSpecialName(self):
        raise NotImplementedError()
    

    def getVersion(self):
        raise NotImplementedError()
    

    def getLicenseId(self):
        raise NotImplementedError()
    

    def getLicenseServers(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def getLicenseServer(self, index):
        raise NotImplementedError()
    

    def getNumberOfLicenseServers(self):
        raise NotImplementedError()
    

    def toHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        raise NotImplementedError()
    

    def isSameId(self, alicenseId):
        raise NotImplementedError()
    

    def isLargerOrDifferentServerList(self, vector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    def isHardSale(self):
        raise NotImplementedError()
    

    def toShortString(self):
        raise NotImplementedError()
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList


