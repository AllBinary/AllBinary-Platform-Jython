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
# package org.allbinary.logic.visual.dhtml.html

from __future__ import absolute_import, division, print_function, unicode_literals



class HtmlTag(object):

    def _init_fields(self):
        if "otherAttributes" not in vars(self): self.otherAttributes = None
    

    def __init__(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        HtmlTag._init_fields(self)
        self.otherAttributes = StdUtil.getInstance().createHashMap()
    

    def addAttribute(self, key, value):
        self.otherAttributes.put(key, value)
# from java.util.HashMap import HashMap
# from org.allbinary.logic.StdUtil import StdUtil


