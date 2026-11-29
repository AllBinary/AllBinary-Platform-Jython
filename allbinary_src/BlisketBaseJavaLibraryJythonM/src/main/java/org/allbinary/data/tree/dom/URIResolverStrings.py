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
# package org.allbinary.data.tree.dom

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class URIResolverStrings(object):
    instance = None

    def _init_fields(self):
        self.IMPORT_URL = "/{import url}"
        self.ATTEMPT = "attempt to use xsl:import: href="
        self.BASE = "\nBase= "
        self.NEW_PATH = "\nNew path= "
        self.NOTE = "\nNote: "
        self.URL_GLOBAL = " is a urlglobal"
        self.REQUIRED_EXTENSION = "\nRequired Extension: "
        self.RESOLVE = "resolve"

    def __init__(self):
        URIResolverStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return URIResolverStrings.instance


def _URIResolverStrings_instance():
    return URIResolverStrings()

lazy_static(URIResolverStrings, "instance", _URIResolverStrings_instance)

