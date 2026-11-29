# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.configuration.feature

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class MultiPlayerGameFeatureFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return MultiPlayerGameFeatureFactory.instance
    

    def __init__(self):
        pass
    

    def addCommands(self, anyType):
        pass


def _MultiPlayerGameFeatureFactory_instance():
    return MultiPlayerGameFeatureFactory()

lazy_static(MultiPlayerGameFeatureFactory, "instance", _MultiPlayerGameFeatureFactory_instance)

