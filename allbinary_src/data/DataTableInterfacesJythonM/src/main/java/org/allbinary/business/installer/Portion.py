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
# package org.allbinary.business.installer

from __future__ import absolute_import, division, print_function, unicode_literals



class Portion(object):

    def _init_fields(self):
        if "current" not in vars(self): self.current = None
        if "total" not in vars(self): self.total = None
    

    def __init__(self, hashMap):
        from ab.java.util.HashMap import HashMap
        Portion._init_fields(self)
        self.current = hashMap.get("current")
        self.total = hashMap.get("total")
    

    def getCurrent(self):
        return self.current
    

    def getTotal(self):
        return self.total
# from java.util.HashMap import HashMap


