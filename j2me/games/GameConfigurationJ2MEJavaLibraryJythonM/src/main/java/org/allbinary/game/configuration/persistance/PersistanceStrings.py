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
# package org.allbinary.game.configuration.persistance

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PersistanceStrings(object):
    instance = None

    def _init_fields(self):
        self.SAVING = "Saving: "
        self.NUMBER_OF_RECORDS = "Number of records: "
        self.LOADING_ID = "Loading data with id: "
        self.LOAD_ALL = "loadAll"
        self.DELETING_WITH_ID = "Deleting data with id: "
        self.CLOSING_RECORDSTORE = "Closing RecordStore"
        self.NOT_SAVING = "Not Saving: "
        self.ERROR_LOADING = "Error Loading gameActionInput: "
        self.ERROR_LOADING_ID = "Error Loading id: "
        self.ID = " id: "
        self.GAME_ACTION_INPUT = " GameActionInput: "

    def __init__(self):
        PersistanceStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PersistanceStrings.instance


def _PersistanceStrings_instance():
    return PersistanceStrings()

lazy_static(PersistanceStrings, "instance", _PersistanceStrings_instance)

