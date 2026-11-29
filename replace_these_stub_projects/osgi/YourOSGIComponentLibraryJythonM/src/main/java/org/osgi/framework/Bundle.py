# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class Bundle(object):
    

    def getSymbolicName(self):
        raise NotImplementedError()
    

    # throws BundleException
    def start_j0(self):
        raise NotImplementedError()
    

    # throws BundleException
    def start_j1(self, options):
        raise NotImplementedError()

    def start(self, *args):
        implementation = Bundle.__dict__.get("start_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, Bundle)(*args)
        return super(Bundle, self).start(*args)


