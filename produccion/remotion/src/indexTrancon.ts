import React from 'react';
import {registerRoot} from 'remotion';
import {TranconRoot} from './v2/Trancon';
import {CoverComp} from './v2/CoverTrancon';
registerRoot(() => React.createElement(React.Fragment, null, React.createElement(TranconRoot), React.createElement(CoverComp)));
