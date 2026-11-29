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
# package org.allbinary.logic.visual.theme

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.data.tables.TableMappingInterface import TableMappingInterface


# Java interface
@java_inherited_overloads
class ThemeInterface(TableMappingInterface):
    

    def getName(self):
        raise NotImplementedError()
    

    def getPath(self):
        raise NotImplementedError()
    

    def getPreviewImageName(self):
        raise NotImplementedError()
    

    def getPreviewImagePath(self):
        raise NotImplementedError()


