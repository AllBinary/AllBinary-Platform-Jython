# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


# Java interface
class Constants(object):
    BUNDLE_SYMBOLICNAME = None
# from org.allbinary.logic.string.StringUtil import StringUtil


def _Constants_BUNDLE_SYMBOLICNAME():
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return StringUtil.getInstance().EMPTY_STRING

lazy_static(Constants, "BUNDLE_SYMBOLICNAME", _Constants_BUNDLE_SYMBOLICNAME)

