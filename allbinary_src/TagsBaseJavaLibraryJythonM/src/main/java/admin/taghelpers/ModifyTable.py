# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.admin.taghelpers.ModifyTableInterface import ModifyTableInterface


class ModifyTable(ModifyTableInterface):

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.tags.TagStrings import TagStrings
        self.commonStrings = CommonStrings.getInstance()
        self.tagStrings = TagStrings.getInstance()

    def __init__(self):
        ModifyTable._init_fields(self)
    

    # throws Exception
    def insert(self):
        raise RuntimeError()
    

    # throws Exception
    def delete(self):
        raise RuntimeError()
    

    # throws Exception
    def update(self):
        raise RuntimeError()
# from org.allbinary.string.CommonStrings import CommonStrings
# from tags.TagStrings import TagStrings


