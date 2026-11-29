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
# package org.allbinary.logic.visual.dhtml.html.head.meta

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_equals


class HtmlMetaAttributeData(object):

    def _init_fields(self):
        if "id" not in vars(self): self.id = 0
        if "name" not in vars(self): self.name = None
    

    def __init__(self, id, value):
        HtmlMetaAttributeData._init_fields(self)
        self.name = value
        self.id = id
    

    def equals(self, htmlMetaAttributeData):
        if htmlMetaAttributeData.id == self.id:
            return True
        else:
            return False

    def __eq__(self, other):
        return self.equals(other)

    __hash__ = object.__hash__
    

    def toString(self):
        return self.name

    def __str__(self):
        return self.toString()


