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
# package bundle.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.util.Map import Map


class ServiceReferenceMap(Map):

    def _init_fields(self):
        if "serviceReference" not in vars(self): self.serviceReference = None
    

    def __init__(self, serviceReference):
        from ab.org.osgi.framework.ServiceReference import ServiceReference
        ServiceReferenceMap._init_fields(self)
        self.serviceReference = serviceReference
    

    def size(self):
        return -1
    

    def isEmpty(self):
        return False
    

    def containsKey(self, key):
        return False
    

    def containsValue(self, value):
        return False
    

    def get(self, key):
        return self.serviceReference.getProperty(key)
    

    def put(self, key, value):
        return None
    

    def remove(self, key):
        return None
    

    def putAll(self, m):
        pass
    

    def clear(self):
        pass
    

    def keySet(self):
        from ab.java.util.Set import Set
        keyStringArray = self.serviceReference.getPropertyKeys()
        return None
    

    def values(self):
        from ab.java.util.Collection import Collection
        return None
    

    def entrySet(self):
        from ab.java.util.Set import Set
        return None
    

    @staticmethod
    def toString(map):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        return unicode(stringBuffer)
# from java.util.Collection import Collection
# from java.util.Set import Set
# from org.osgi.framework.ServiceReference import ServiceReference
# from org.allbinary.logic.string.StringMaker import StringMaker


