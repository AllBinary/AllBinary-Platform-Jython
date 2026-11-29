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
# package org.allbinary.business.entry

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class EntryData(object):
    instance = None

    def _init_fields(self):
        self.ID = "ENTRY_ID"
        self.ENCRYPTION = "ENTRY_ENCRYPTION"
        self.TIMECREATED = "ENTRY_TIMECREATED"
        self.LASTMODIFIED = "ENTRY_LASTMODIFIED"
        self.DEFAULT = "ENTRY_DEFAULT"
        self.SPECIAL = "ENTRY_SPECIAL"
        self.ENABLE = "ENTRY_ENABLE"
        self.YES = "Yes"
        self.NO = "No"
    

    @staticmethod
    def getInstance():
        return EntryData.instance
    

    def __init__(self):
        EntryData._init_fields(self)


def _EntryData_instance():
    return EntryData()

lazy_static(EntryData, "instance", _EntryData_instance)

