# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AndroidResources(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.testgamedemo.R import R
        self.drawable = drawable()
        self.id = id()
        self.layout = layout()
        self.raw = raw()
        self.string = string()

    def __init__(self):
        AndroidResources._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AndroidResources.instance
# from org.allbinary.game.testgamedemo.R import R


def _AndroidResources_instance():
    return AndroidResources()

lazy_static(AndroidResources, "instance", _AndroidResources_instance)

