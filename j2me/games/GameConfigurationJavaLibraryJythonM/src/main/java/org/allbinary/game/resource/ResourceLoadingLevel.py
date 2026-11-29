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
# package org.allbinary.game.resource

from __future__ import absolute_import, division, print_function, unicode_literals



class ResourceLoadingLevel(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "level" not in vars(self): self.level = 0
    

    def __init__(self, name, level):
        ResourceLoadingLevel._init_fields(self)
        self.name = name
        self.level = level
    

    def getLevel(self):
        return self.level
    

    def getName(self):
        return self.name


